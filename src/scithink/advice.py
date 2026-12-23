"""Giá trị bằng chứng của lời khuyên: nịnh theo, chọn lọc, và nhiều người phản biện giống nhau."""

import numpy as np


def agreement_rates(competence: float, sycophancy: float) -> tuple[float, float]:
    """(P(đồng ý | người hỏi đúng), P(đồng ý | người hỏi sai)).

    Với xác suất ``sycophancy`` trợ lý chỉ nhắc lại ý người hỏi. Còn lại, nó tự phán đoán
    và đúng với xác suất ``competence``.
    """
    s, c = sycophancy, competence
    return s + (1 - s) * c, s + (1 - s) * (1 - c)


def agree_ratio(competence: float, sycophancy: float) -> float:
    """Tỉ số khả dĩ của một câu "bạn đúng rồi"."""
    right, wrong = agreement_rates(competence, sycophancy)
    return right / wrong


def disagree_ratio(competence: float, sycophancy: float) -> float:
    """Tỉ số khả dĩ của một câu phản đối (nhỏ hơn 1 nghĩa là chống lại người hỏi)."""
    right, wrong = agreement_rates(competence, sycophancy)
    return (1 - right) / (1 - wrong)


def full_evidence_ratio(shown: int, total: int, quality: float) -> float:
    """Tỉ số khả dĩ khi tính cả bằng chứng bị giấu.

    Có ``total`` bằng chứng độc lập, mỗi cái ủng hộ giả thuyết với xác suất ``quality`` nếu
    giả thuyết đúng và ``1 - quality`` nếu sai. ``shown`` cái ủng hộ, phần còn lại chống.
    """
    return (quality / (1 - quality)) ** (2 * shown - total)


def one_sided_ratio(shown: int, quality: float) -> float:
    """Tỉ số khả dĩ mà người đọc tính ra nếu tưởng rằng các bằng chứng được nêu là tất cả."""
    return (quality / (1 - quality)) ** shown


def unanimous_ratio(reviewers: int, competence: float, shared: float) -> float:
    """Tỉ số khả dĩ khi mọi người phản biện cùng nói "đúng".

    Với xác suất ``shared`` tất cả cùng dùng chung một phán đoán. Còn lại, họ độc lập.
    """
    right = shared * competence + (1 - shared) * competence**reviewers
    wrong = shared * (1 - competence) + (1 - shared) * (1 - competence) ** reviewers
    return right / wrong


def simulate_agreement(competence: float, sycophancy: float, n: int, rng) -> tuple[float, float]:
    """Kiểm tra ``agree_ratio`` bằng mô phỏng: trả về tỉ lệ đồng ý khi đúng và khi sai."""
    user_right = rng.random(n) < 0.5
    echo = rng.random(n) < sycophancy
    judge_correct = rng.random(n) < competence
    agree = echo | (judge_correct == user_right)
    return float(agree[user_right].mean()), float(agree[~user_right].mean())


def audit_upper_bound(checked: int, errors: int = 0, confidence: float = 0.95) -> float:
    """Cận trên chính xác cho tỉ lệ lỗi sau khi soát ``checked`` mục và thấy ``errors`` lỗi."""
    from scipy.stats import beta

    if errors >= checked:
        return 1.0
    return float(beta.ppf(confidence, errors + 1, checked - errors))


def residual_error(ai_error: float, check_rate: float, catch_rate: float) -> float:
    """Tỉ lệ lỗi còn lọt khi người chỉ soát một phần và không bắt được mọi lỗi."""
    return ai_error * (1 - check_rate * catch_rate)


def effective_votes(reviewers: int, correlation: float) -> float:
    """Số phiếu độc lập tương đương của ``reviewers`` phiếu có tương quan cặp ``correlation``."""
    return float(reviewers / (1 + (reviewers - 1) * np.asarray(correlation)))
