"""Ràng buộc giữa bài giảng, code và quy ước biên soạn."""

import contextlib
import io
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PAGES = sorted(DOCS.rglob("*.md"))
LESSONS = [p for p in PAGES if re.match(r"[a-e]-", p.parent.name)]
SOURCES = (DOCS / "phu-luc" / "tai-lieu.md").read_text()


def ids(pattern: str, text: str) -> set[str]:
    return {f"{a}_{b}" for a, b in re.findall(pattern, text)}


def test_moi_menh_de_deu_co_test_va_nguoc_lai():
    docs = "\n".join(p.read_text() for p in PAGES)
    tests = "\n".join(p.read_text() for p in Path(__file__).parent.glob("test_*.py"))
    stated = ids(r'!!! theorem "Mệnh đề ([A-E]\d)\.(\d+)', docs)
    assert stated == ids(r"def test_([A-E]\d)_(\d+)_", tests)
    assert ids(r"Mệnh đề \[?([A-E]\d)\.(\d+)", docs) <= stated


def test_moi_menh_de_deu_co_chung_minh():
    for page in PAGES:
        text = page.read_text()
        assert text.count("!!! theorem") == text.count("??? proof"), page.name


def test_du_20_bai_va_dung_cau_truc():
    assert len(LESSONS) == 20
    for page in LESSONS:
        text = page.read_text()
        for part in (
            "**Câu hỏi của bài.**",
            '!!! predict "Làm trước khi đọc',
            "## Hiểu sai thường gặp",
            "## Việc mang về",
            "## Bài tập",
            "[Lời giải phần",
        ):
            assert text.count(part) == 1, f"{page.name}: {part}"
        if page.parent.name[0] in "cd":
            assert text.count("## Khi có AI tham gia") == 1, page.name


def test_moi_bai_tap_co_loi_giai():
    for page in LESSONS:
        code = page.read_text().split(".")[0].removeprefix("# ")
        answers = (DOCS / "loi-giai" / f"{code[0].lower()}.md").read_text()
        section = answers.split(f"## {code}\n")[1].split("\n## ")[0]
        assert re.findall(r"\*\*Bài (\d)\.\*\*", section) == ["1", "2", "3"], code


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_doan_code_trong_bai_chay_duoc(page):
    for block in re.findall(r"^```python\n(.*?)^```", page.read_text(), re.S | re.M):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(compile(block, str(page), "exec"), {})
        for shown in re.findall(r"print\(.*#\s*([\d.]+)", block):
            digits = len(shown.split(".")[1])
            values = [f"{float(v):.{digits}f}" for v in re.findall(r"[\d.]+", out.getvalue())]
            assert shown in values, f"{page.name}: {shown} không có trong {values}"


def test_moi_trich_dan_deu_co_trong_danh_muc():
    pattern = r"https://(?:doi\.org|arxiv\.org/abs)/[^\s]+?(?=\)[\s);:.,]|\)$|\)\))"
    listed = set(re.findall(pattern, SOURCES, re.M))
    cited = {u for p in PAGES for u in re.findall(pattern, p.read_text(), re.M)}
    assert len(listed) > 60
    assert cited <= listed, cited - listed
    lessons = "\n".join(p.read_text() for p in LESSONS)
    assert not [u for u in listed if u not in lessons], "có nguồn không được bài nào dùng"


def test_quy_uoc_van_phong():
    for page in [*PAGES, ROOT / "README.X.md", *(ROOT / "ho-so").iterdir()]:
        if page.is_dir():
            continue
        text = page.read_text()
        assert "\u2014" not in text, f"{page.name}: có gạch ngang dài"
        assert not re.search(r"\btôi\b", text, re.I), f"{page.name}: xưng tôi"
        assert "bịa" not in text.lower(), page.name


def test_readme_dung_ten():
    assert (ROOT / "README.X.md").exists()
    assert not (ROOT / "README.md").exists()
