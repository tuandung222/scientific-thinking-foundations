"""Biến gây nhiễu và biến va chạm (bài C4)."""

import numpy as np


def slope(y: np.ndarray, *columns: np.ndarray) -> float:
    """Hệ số hồi quy tuyến tính của cột đầu tiên, có điều chỉnh các cột còn lại."""
    design = np.column_stack([np.ones(len(y)), *columns])
    return float(np.linalg.lstsq(design, y, rcond=None)[0][1])


def confounded(n: int, rng, effect: float = 0.0) -> dict:
    """Năng lực sẵn có đẩy cả việc dùng công cụ lẫn kết quả. ``effect`` là tác dụng thật."""
    ability = rng.normal(size=n)
    use = ability + rng.normal(size=n)
    result = effect * use + ability + rng.normal(size=n)
    return {"bỏ qua": slope(result, use), "điều chỉnh": slope(result, use, ability)}


def collider(n: int, rng, keep: float = 0.1) -> dict:
    """Tính mới và độ chặt chẽ độc lập, nhưng paper chỉ được nhận khi tổng hai điểm cao."""
    novelty, rigor = rng.normal(size=(2, n))
    score = novelty + rigor
    accepted = score > np.quantile(score, 1 - keep)
    return {
        "mọi bản thảo": float(np.corrcoef(novelty, rigor)[0, 1]),
        "chỉ bản được nhận": float(np.corrcoef(novelty[accepted], rigor[accepted])[0, 1]),
        "novelty": novelty,
        "rigor": rigor,
        "accepted": accepted,
    }
