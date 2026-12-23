"""Hồ sơ 4 (tình huống giả định, dữ liệu sinh ngẫu nhiên để luyện tập).

BÁO CÁO: "Mười mô hình ngôn ngữ độc lập đã soát 1000 bước chứng minh. Mỗi mô hình phán đoán đúng
80% số bước. Khi cả mười cùng nói một bước là đúng, xác suất cả mười cùng sai chỉ là 0.2^10, tức
khoảng một phần mười triệu. Vì vậy các bước được cả mười đồng ý không cần người soát lại."

Nhiệm vụ: tìm giả định sai trong phép tính, rồi dùng dữ liệu để ước lượng con số thật.
"""

import numpy as np


def phieu(seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Trả về (bước nào thật sự đúng, ma trận phiếu 1000 x 10 với True nghĩa là "đúng")."""
    rng = np.random.default_rng(seed)
    dung = rng.random(1000) < 0.7
    doc_lap = rng.random((1000, 10)) < 0.8
    chung = np.repeat(rng.random((1000, 1)) < 0.8, 10, axis=1)
    dung_chung = rng.random((1000, 1)) < 0.6
    phan_doan_dung = np.where(dung_chung, chung, doc_lap)
    return dung, phan_doan_dung == dung[:, None]


def bao_cao() -> float:
    return 0.2**10


if __name__ == "__main__":
    dung, votes = phieu()
    print(f"Số bước được cả mười mô hình đồng ý: {int(votes.all(1).sum())}")
    print(f"Xác suất sai mà báo cáo nêu: {bao_cao():.1e}")
