"""Đánh giá mô hình: chọn seed, công tinh chỉnh không cân, và rò rỉ dữ liệu (bài D2)."""

import numpy as np


def tuning_advantage(tries_new: int, tries_baseline: int = 1) -> float:
    """P(phương pháp mới thắng) khi hai phương pháp thật ra như nhau, mỗi bên lấy lần tốt nhất."""
    return tries_new / (tries_new + tries_baseline)


def expected_best(tries: int, sd: float, runs: int, rng) -> float:
    """Mức vượt trung bình kỳ vọng của lần tốt nhất trong ``tries`` lần chạy, nhiễu chuẩn."""
    return float(rng.normal(0, sd, (runs, tries)).max(1).mean())


def noise_dataset(samples: int, features: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Đặc trưng và nhãn độc lập với nhau: không mô hình nào có thể hơn 50% về lâu dài."""
    y = rng.permutation(np.arange(samples) % 2)
    return rng.normal(size=(samples, features)), y


def top_features(x: np.ndarray, y: np.ndarray, keep: int) -> np.ndarray:
    gap = x[y == 1].mean(0) - x[y == 0].mean(0)
    return np.argsort(-np.abs(gap))[:keep]


def centroid_predict(x_train, y_train, x_test) -> np.ndarray:
    """Bộ phân loại theo tâm gần nhất."""
    one, zero = x_train[y_train == 1].mean(0), x_train[y_train == 0].mean(0)
    return (((x_test - one) ** 2).sum(1) < ((x_test - zero) ** 2).sum(1)).astype(int)


def cross_validate(x, y, keep: int, folds: int, select_inside: bool, rng) -> float:
    """Độ chính xác kiểm định chéo, chọn đặc trưng trong từng fold hoặc trên toàn bộ dữ liệu."""
    order = rng.permutation(len(y))
    chosen = top_features(x, y, keep)
    correct = 0
    for test in np.array_split(order, folds):
        train = np.setdiff1d(order, test)
        cols = top_features(x[train], y[train], keep) if select_inside else chosen
        guess = centroid_predict(x[train][:, cols], y[train], x[test][:, cols])
        correct += int((guess == y[test]).sum())
    return correct / len(y)
