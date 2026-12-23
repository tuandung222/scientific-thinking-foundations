"""Đối chiếu danh mục tài liệu với Crossref và arXiv (bài C2, E2).

Chạy: ``uv run python -m scithink.references docs/phu-luc/tai-lieu.md``
Mỗi hàng của bảng Markdown có DOI hoặc mã arXiv sẽ được tra tên bài đã đăng ký.

Công cụ chỉ trả lời hai câu: mã có tồn tại không, và mã có dẫn tới đúng bài không.
Câu thứ ba, bài có nói điều được gán cho nó không, vẫn phải mở bài ra đọc.
"""

import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DOI = re.compile(r"10\.\d{4,9}/[^\s|\]\"]+")
ARXIV = re.compile(r"(?:arXiv[ :]|arxiv\.org/abs/)([a-z\-]+/\d{7}|\d{4}\.\d{4,5})", re.I)
AGENT = {"User-Agent": "reference-checker/0.1"}


def words(text: str) -> set[str]:
    text = unicodedata.normalize("NFKD", html.unescape(re.sub(r"<[^>]+>", " ", text))).lower()
    return {w for w in re.findall(r"[a-z0-9]+", text) if len(w) > 2}


def coverage(registered: str, row: str) -> float:
    """Tỉ lệ từ trong tên bài đã đăng ký có xuất hiện ở hàng đang soát.

    Danh mục hay bỏ phụ đề, nên phần trước dấu hai chấm cũng được tính riêng nếu đủ dài.
    """
    main = words(registered.split(":")[0])
    candidates = [words(registered)] + ([main] if len(main) >= 3 else [])
    return max((len(t & words(row)) / len(t) for t in candidates if t), default=0.0)


def identifier(row: str) -> tuple[str, str] | None:
    """Mã đầu tiên trong một hàng: ("doi", ...) hoặc ("arxiv", ...)."""
    if found := DOI.search(row):
        doi = found.group().rstrip(".,;*")
        if doi.count(")") > doi.count("("):
            doi = doi.rstrip(")")
        return "doi", doi
    if found := ARXIV.search(row):
        return "arxiv", found.group(1)
    return None


def rows_with_identifier(text: str) -> list[tuple[str, tuple[str, str]]]:
    rows = [line for line in text.splitlines() if line.startswith("|")]
    return [(row, code) for row in rows if (code := identifier(row))]


def crossref(doi: str) -> tuple[str | None, list[str]]:
    """(tên đã đăng ký hoặc None nếu không tồn tại, các thông báo sau xuất bản)."""
    page = _get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/()"))
    if page is None:
        return None, []
    record = json.loads(page)["message"]
    notices = sorted({f"{u['type']} {u['DOI']}" for u in record.get("updated-by", [])})
    return " ".join(record.get("title") or [""]), notices


def arxiv(codes: list[str]) -> dict[str, str]:
    """Tên bài theo mã, gộp trong một truy vấn. Mã không tồn tại sẽ vắng mặt."""
    if not codes:
        return {}
    query = f"max_results={len(codes)}&id_list={','.join(codes)}"
    page = _get(f"https://export.arxiv.org/api/query?{query}") or ""
    titles = {}
    for entry in re.findall(r"<entry>(.*?)</entry>", page, re.S):
        code = re.search(r"<id>[^<]*/abs/(.*?)(?:v\d+)?</id>", entry)
        title = re.search(r"<title>(.*?)</title>", entry, re.S)
        if code and title:
            titles[code.group(1)] = " ".join(title.group(1).split())
    return titles


def _get(url: str, attempts: int = 5) -> str | None:
    """Tải một trang. Trả về None nếu mã không tồn tại, chờ rồi thử lại nếu bị giới hạn tốc độ."""
    request = urllib.request.Request(url, headers=AGENT)
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=30) as reply:
                return reply.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if error.code != 429 or attempt == attempts - 1:
                raise
            wait = error.headers.get("Retry-After", "")
            time.sleep(min(int(wait), 30) if wait.isdigit() else 2 ** (attempt + 1))


def verdict(row: str, code: str, title: str | None, notices: list[str]) -> tuple[bool, str]:
    if title is None:
        return False, f"KHÔNG TỒN TẠI  {code}"
    if coverage(title, row) < 0.6:
        return False, f"SAI BÀI        {code}: mã này là '{title}'"
    return True, f"khớp           {code}" + (f"  [{'; '.join(notices)}]" if notices else "")


def check(path: str) -> int:
    rows = rows_with_identifier(Path(path).read_text())
    titles = arxiv([code for _, (kind, code) in rows if kind == "arxiv"])

    def one(item) -> tuple[bool, str]:
        row, (kind, code) = item
        try:
            title, notices = (titles.get(code), []) if kind == "arxiv" else crossref(code)
        except OSError as error:
            return False, f"CHƯA TRA ĐƯỢC  {code}: {error}"
        return verdict(row, code, title, notices)

    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(one, rows))
    for _, line in results:
        print(line)
    problems = sum(not ok for ok, _ in results)
    if not rows:
        print("Không đọc được mục nào. Công cụ chỉ đọc hàng bảng Markdown có DOI hoặc mã arXiv.")
        return 1
    print(f"Đã tra {len(results)} mục. Số mục cần xem lại: {problems}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    raise SystemExit(1 if check(sys.argv[1]) else 0)
