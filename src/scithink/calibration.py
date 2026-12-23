"""Chấm sổ dự đoán: điểm Brier và bảng hiệu chuẩn (bài A3, E3).

Chạy: ``uv run python -m scithink.calibration so-du-doan.csv``
Tệp CSV cần hai cột ``xac_suat`` (0 đến 1) và ``ket_qua`` (0 hoặc 1).
Dòng chưa có kết quả thì để trống cột ``ket_qua``.
"""

import csv
import sys

import numpy as np


def brier(prob, outcome) -> float:
    prob, outcome = np.asarray(prob, float), np.asarray(outcome, float)
    return float(((prob - outcome) ** 2).mean())


def calibration_table(prob, outcome, edges=(0, 0.2, 0.4, 0.6, 0.8, 1.0)) -> list[dict]:
    """Mỗi hàng: khoảng xác suất, số dự đoán, xác suất nêu ra trung bình, tần suất xảy ra."""
    prob, outcome = np.asarray(prob, float), np.asarray(outcome, float)
    bins = np.clip(np.digitize(prob, edges[1:-1]), 0, len(edges) - 2)
    rows = []
    for i in range(len(edges) - 1):
        mask = bins == i
        if mask.any():
            rows.append(
                {
                    "khoảng": f"{edges[i]:.1f}-{edges[i + 1]:.1f}",
                    "số dự đoán": int(mask.sum()),
                    "nêu ra": float(prob[mask].mean()),
                    "xảy ra": float(outcome[mask].mean()),
                }
            )
    return rows


def decomposition(prob, outcome) -> dict:
    """Tách Brier thành sai lệch hiệu chuẩn, độ phân giải và bất định (gộp theo giá trị nêu ra)."""
    prob, outcome = np.asarray(prob, float), np.asarray(outcome, float)
    base = outcome.mean()
    reliability = resolution = 0.0
    for value in np.unique(prob):
        mask = prob == value
        freq = outcome[mask].mean()
        reliability += mask.mean() * (value - freq) ** 2
        resolution += mask.mean() * (freq - base) ** 2
    return {
        "hiệu chuẩn": float(reliability),
        "phân giải": float(resolution),
        "bất định": float(base * (1 - base)),
    }


def read_log(path: str) -> tuple[list[float], list[int]]:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = [r for r in csv.DictReader(handle) if (r["ket_qua"] or "").strip()]
    prob = [float(r["xac_suat"]) for r in rows]
    outcome = [int(r["ket_qua"]) for r in rows]
    if not rows:
        raise ValueError("Chưa có dự đoán nào đã biết kết quả.")
    if not all(0 <= p <= 1 for p in prob) or not set(outcome) <= {0, 1}:
        raise ValueError("xac_suat phải nằm trong [0, 1], ket_qua phải là 0 hoặc 1.")
    return prob, outcome


def main(argv: list[str]) -> None:
    if len(argv) != 1:
        raise SystemExit(__doc__)
    prob, outcome = read_log(argv[0])
    base = float(np.mean(outcome))
    print(f"Số dự đoán đã có kết quả: {len(prob)}")
    print(f"Brier: {brier(prob, outcome):.3f} (luôn nói 50% thì được 0.250)")
    print(f"Brier nếu luôn nói tần suất chung {base:.2f}: {base * (1 - base):.3f}")
    for row in calibration_table(prob, outcome):
        print(
            f"  {row['khoảng']}: {row['số dự đoán']} dự đoán, "
            f"nêu ra {row['nêu ra']:.2f}, xảy ra {row['xảy ra']:.2f}"
        )
    if len(prob) < 50:
        print("Ít hơn 50 dự đoán: từng khoảng còn dao động mạnh, chưa nên kết luận.")


if __name__ == "__main__":
    main(sys.argv[1:])
