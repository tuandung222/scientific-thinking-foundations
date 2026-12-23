"""Hồ sơ 2 (tình huống giả định, dữ liệu sinh ngẫu nhiên để luyện tập).

BÁO CÁO: "Phương pháp mới vượt baseline trên tập test. Cả hai được huấn luyện với cùng kiến trúc,
cùng dữ liệu. Cấu hình tốt nhất của phương pháp mới cao hơn baseline rõ rệt."

Nhiệm vụ: đọc code, viết ra vì sao kết luận trên không đứng vững, rồi sửa code để kiểm tra.
"""

import numpy as np


def huan_luyen(rng, cau_hinh: str) -> float:
    """Trả về độ chính xác trên tập test 1000 mẫu của một lần huấn luyện."""
    chat_luong = 0.80 + rng.normal(0, 0.01)
    return rng.binomial(1000, chat_luong) / 1000


def bao_cao(seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    baseline = huan_luyen(rng, "mặc định")
    ung_vien = [huan_luyen(rng, f"cấu hình {i}") for i in range(20)]
    return max(ung_vien), baseline


if __name__ == "__main__":
    moi, cu = bao_cao()
    print(f"Phương pháp mới: {moi:.1%}   Baseline: {cu:.1%}   Chênh: {100 * (moi - cu):+.1f} điểm")
