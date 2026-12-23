"""Hồ sơ 3 (tình huống giả định, dữ liệu sinh ngẫu nhiên để luyện tập).

BÁO CÁO: "Khảo sát 400 nghiên cứu sinh cho thấy ai dùng trợ lý AI nhiều hơn thì có nhiều bài báo
hơn. Tương quan dương và p rất nhỏ. Các trường nên khuyến khích dùng AI để tăng công bố."

Nhiệm vụ: vẽ sơ đồ nhân quả, nêu ít nhất một giải thích khác, rồi dùng cột còn lại để kiểm tra.
"""

import numpy as np
from scipy import stats


def khao_sat(seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    nam_thu = rng.integers(1, 6, 400)
    gio_dung_ai = 2.0 * nam_thu + rng.normal(0, 2, 400)
    so_bai = rng.poisson(0.6 * nam_thu)
    return {"nam_thu": nam_thu, "gio_dung_ai": gio_dung_ai, "so_bai": so_bai}


def bao_cao(seed: int = 0) -> tuple[float, float]:
    d = khao_sat(seed)
    r, p = stats.pearsonr(d["gio_dung_ai"], d["so_bai"])
    return float(r), float(p)


if __name__ == "__main__":
    r, p = bao_cao()
    print(f"Tương quan giữa giờ dùng AI và số bài: r = {r:.2f}, p = {p:.1e}")
