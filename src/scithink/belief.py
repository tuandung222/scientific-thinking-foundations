"""Cập nhật niềm tin bằng tỉ số khả dĩ (bài A2, A3, C3)."""

import numpy as np


def posterior(prior: float, p_if_true: float, p_if_false: float) -> float:
    """Xác suất giả thuyết đúng sau khi thấy một quan sát."""
    top = prior * p_if_true
    return top / (top + (1 - prior) * p_if_false)


def positive_predictive_value(prior: float, power: float = 0.8, alpha: float = 0.05) -> float:
    """Tỉ lệ kết quả "có ý nghĩa thống kê" là đúng, khi phân tích hoàn toàn trung thực."""
    return posterior(prior, power, alpha)


def expected_information(prior, likelihood) -> float:
    """Thông tin kỳ vọng (bit) của một thí nghiệm.

    ``likelihood[h][r]`` là xác suất thấy kết quả ``r`` nếu giả thuyết ``h`` đúng.
    """
    prior = np.asarray(prior, float)
    likelihood = np.asarray(likelihood, float)
    joint = prior[:, None] * likelihood
    marginal = joint.sum(axis=0)
    independent = prior[:, None] * marginal
    mask = joint > 0
    return float((joint[mask] * np.log2(joint[mask] / independent[mask])).sum())
