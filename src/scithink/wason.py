"""Trò chơi 2-4-6 của Wason (bài C3).

Chạy: ``uv run python -m scithink.wason 1`` (có 4 quy luật ẩn, đánh số 1 đến 4).
Nhập ba số cách nhau bởi dấu cách để thử. Nhập ``chot`` khi muốn dừng và xem quy luật.
"""

import sys

RULES = {
    1: ("ba số tăng dần", lambda a, b, c: a < b < c),
    2: ("tổng ba số là số chẵn", lambda a, b, c: (a + b + c) % 2 == 0),
    3: ("cả ba số đều nhỏ hơn 100", lambda a, b, c: max(a, b, c) < 100),
    4: ("số cuối là số lớn nhất", lambda a, b, c: c > max(a, b)),
}


def fits(rule: int, triple: tuple[int, int, int]) -> bool:
    return bool(RULES[rule][1](*triple))


def main(argv: list[str]) -> None:
    if len(argv) != 1 or argv[0] not in {str(k) for k in RULES}:
        raise SystemExit(__doc__)
    rule = int(argv[0])
    print("Bộ 2 4 6 đúng quy luật. Hãy tìm quy luật.")
    yes = no = 0
    while True:
        try:
            line = input("Ba số (hoặc chot): ").strip()
        except EOFError:
            line = "chot"
        if line == "chot":
            break
        try:
            a, b, c = (int(t) for t in line.split())
        except ValueError:
            print("Cần đúng ba số nguyên.")
            continue
        ok = fits(rule, (a, b, c))
        yes, no = yes + ok, no + (not ok)
        print("ĐÚNG quy luật" if ok else "KHÔNG đúng quy luật")
    print(f"Quy luật: {RULES[rule][0]}. Đã thử {yes + no} bộ, {no} bộ bị bác bỏ.")


if __name__ == "__main__":
    main(sys.argv[1:])
