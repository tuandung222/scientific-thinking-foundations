"""Hồ sơ 1 (tình huống giả định, dữ liệu sinh ngẫu nhiên để luyện tập).

BÁO CÁO: "Với 50 bệnh nhân và 5000 đặc trưng, bộ phân loại đạt độ chính xác kiểm định chéo cao.
Mô hình đơn giản, dùng 5-fold, nên kết quả đáng tin."

Nhiệm vụ: đọc code, viết ra vì sao kết luận trên không đứng vững, rồi sửa code để kiểm tra.
"""

import numpy as np


def bao_cao(seed: int = 0) -> float:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(50, 5000))
    y = rng.permutation(np.arange(50) % 2)

    # Giữ lại 20 đặc trưng phân biệt hai lớp tốt nhất
    gap = np.abs(x[y == 1].mean(0) - x[y == 0].mean(0))
    x = x[:, np.argsort(-gap)[:20]]

    # Kiểm định chéo 5-fold với bộ phân loại theo tâm gần nhất
    order = rng.permutation(50)
    correct = 0
    for test in np.array_split(order, 5):
        train = np.setdiff1d(order, test)
        one = x[train][y[train] == 1].mean(0)
        zero = x[train][y[train] == 0].mean(0)
        near_one = ((x[test] - one) ** 2).sum(1) < ((x[test] - zero) ** 2).sum(1)
        correct += int((near_one == y[test]).sum())
    return correct / 50


if __name__ == "__main__":
    print(f"Độ chính xác kiểm định chéo: {bao_cao():.0%}")
