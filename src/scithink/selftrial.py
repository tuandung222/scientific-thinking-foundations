"""Tự thử nghiệm trên một người: chia ngẫu nhiên theo cặp và kiểm định hoán vị (bài E3).

Tạo lịch 10 cặp: ``uv run python -m scithink.selftrial 10 2026``
"""

import itertools
import sys

import numpy as np


def schedule(pairs: int, seed: int) -> list[tuple[str, str]]:
    """Mỗi cặp gồm hai việc tương đương; tung xu để chọn việc nào được dùng AI."""
    rng = np.random.default_rng(seed)
    return [("AI", "không AI") if flip else ("không AI", "AI") for flip in rng.random(pairs) < 0.5]


def paired_permutation(differences) -> float:
    """p-value hai phía, liệt kê mọi cách đổi dấu (tối đa 20 cặp)."""
    d = np.asarray(differences, float)
    if len(d) > 20:
        raise ValueError("Quá 20 cặp: hãy lấy mẫu ngẫu nhiên các cách đổi dấu.")
    signs = np.array(list(itertools.product([1, -1], repeat=len(d))))
    means = np.abs((signs * d).mean(1))
    return float((means >= abs(d.mean()) - 1e-12).mean())


def paired_power(effect: float, pairs: int, runs: int, rng, alpha: float = 0.05) -> float:
    """Xác suất phát hiện hiệu ứng ``effect`` (tính theo độ lệch chuẩn của hiệu trong cặp)."""
    d = rng.normal(effect, 1, (runs, pairs))
    signs = np.array(list(itertools.product([1, -1], repeat=pairs)))
    null = np.abs(d @ signs.T) / pairs
    observed = np.abs(d.mean(1))[:, None]
    return float(((null >= observed - 1e-12).mean(1) < alpha).mean())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    for i, (first, second) in enumerate(schedule(int(sys.argv[1]), int(sys.argv[2])), 1):
        print(f"Cặp {i:2d}: việc A = {first:8s} | việc B = {second}")
