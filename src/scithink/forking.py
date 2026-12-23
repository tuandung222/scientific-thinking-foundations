"""Nhiều lối phân tích, lực thống kê và hiện tượng thổi phồng hiệu ứng (bài C5)."""

import numpy as np
from scipy import stats


def any_false_positive(looks: int, alpha: float = 0.05) -> float:
    """Xác suất có ít nhất một kết quả dương tính giả trong ``looks`` phép thử độc lập."""
    return 1 - (1 - alpha) ** looks


def two_sample_power(effect: float, per_group: int, alpha: float = 0.05) -> float:
    """Lực thống kê của t-test hai phía, hai nhóm bằng nhau, hiệu ứng chuẩn hóa ``effect``."""
    df = 2 * per_group - 2
    shift = effect * np.sqrt(per_group / 2)
    cut = stats.t.ppf(1 - alpha / 2, df)
    return float(stats.nct.sf(cut, df, shift) + stats.nct.cdf(-cut, df, shift))


def winners_curse(effect: float, per_group: int, runs: int, rng, alpha: float = 0.05) -> dict:
    """Mô phỏng nhiều nghiên cứu giống nhau, rồi chỉ nhìn những nghiên cứu có p < alpha."""
    a = rng.normal(effect, 1, (runs, per_group))
    b = rng.normal(0, 1, (runs, per_group))
    diff = a.mean(1) - b.mean(1)
    p = stats.ttest_ind(a, b, axis=1).pvalue
    hit = p < alpha
    return {
        "power": float(hit.mean()),
        "exaggeration": float(np.abs(diff[hit]).mean() / abs(effect)),
        "wrong_sign": float((np.sign(diff[hit]) != np.sign(effect)).mean()),
    }


def flexible_analysis(runs: int, rng, per_group: int = 20, extra: int = 10) -> dict:
    """Tỉ lệ dương tính giả khi nhà nghiên cứu được phép thử vài lối phân tích hợp lý.

    Dữ liệu là nhiễu thuần túy. Hai biến kết quả tương quan 0.5. Các lối được thêm dần:
    chọn biến kết quả, bỏ điểm ngoại lai, thu thêm mẫu khi chưa đạt p < 0.05.
    """
    size = per_group + extra
    chol = np.linalg.cholesky(np.array([[1, 0.5], [0.5, 1]]))
    x = rng.normal(size=(runs, 2, size, 2)) @ chol.T  # runs, nhóm, người, biến kết quả
    y = np.concatenate([x, x.mean(-1, keepdims=True)], axis=-1)

    def pvalues(data):
        n = (~np.isnan(data)).sum(2)
        mean, var = np.nanmean(data, axis=2), np.nanvar(data, axis=2, ddof=1)
        df = n[:, 0] + n[:, 1] - 2
        pooled = ((n - 1) * var).sum(1) / df
        t = (mean[:, 0] - mean[:, 1]) / np.sqrt(pooled * (1 / n[:, 0] + 1 / n[:, 1]))
        return 2 * stats.t.sf(np.abs(t), df)

    def trimmed(data):
        z = (data - data.mean(2, keepdims=True)) / data.std(2, ddof=1, keepdims=True)
        return np.where(np.abs(z) > 2, np.nan, data)

    small = y[:, :, :per_group]
    first = pvalues(small)
    first_trim = pvalues(trimmed(small))
    later = pvalues(y)
    later_trim = pvalues(trimmed(y))
    outcomes = first.min(1)
    outliers = np.minimum(outcomes, first_trim.min(1))
    stopping = np.minimum(outliers, np.minimum(later.min(1), later_trim.min(1)))
    return {
        "một phép thử định trước": float((first[:, 0] < 0.05).mean()),
        "thêm lựa chọn biến kết quả": float((outcomes < 0.05).mean()),
        "thêm lựa chọn bỏ ngoại lai": float((outliers < 0.05).mean()),
        "thêm lựa chọn thu thêm mẫu": float((stopping < 0.05).mean()),
    }
