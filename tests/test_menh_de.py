"""Mỗi mệnh đề đánh số trong giáo trình có ít nhất một test cùng số hiệu."""

import math

import numpy as np
import pytest

from scithink import advice, belief, causal, evaluation, forking, selftrial
from scithink.calibration import brier


def rng(seed: int = 0):
    return np.random.default_rng(seed)


def test_A2_1_ti_so_kha_di_nhan_voi_ti_le_cuoc():
    for prior, beta, alpha in [(0.3, 0.8, 0.3), (0.3, 0.9, 0.05), (0.01, 0.5, 0.2)]:
        post = belief.posterior(prior, beta, alpha)
        assert post / (1 - post) == pytest.approx(beta / alpha * prior / (1 - prior))
    assert belief.posterior(0.3, 1.0, 1.0) == pytest.approx(0.3)


def test_A3_1_brier_ky_vong_dat_cuc_tieu_tai_niem_tin_that():
    grid = np.linspace(0, 1, 1001)
    for q in (0.1, 0.5, 0.83):
        score = q * (grid - 1) ** 2 + (1 - q) * grid**2
        assert grid[score.argmin()] == pytest.approx(q, abs=1e-3)
        np.testing.assert_allclose(score, (grid - q) ** 2 + q * (1 - q))


def test_B2_1_dong_y_mat_gia_phan_doi_giu_gia():
    s = np.linspace(0, 0.999, 300)
    for c in (0.6, 0.9):
        agree = np.array([advice.agree_ratio(c, v) for v in s])
        assert (np.diff(agree) < 0).all()
        assert agree[0] == pytest.approx(c / (1 - c))
        assert advice.agree_ratio(c, 1.0) == 1
        disagree = [advice.disagree_ratio(c, v) for v in s]
        np.testing.assert_allclose(disagree, (1 - c) / c, rtol=1e-9)


def test_B2_1_khop_voi_mo_phong():
    seen = advice.simulate_agreement(0.9, 0.5, 400_000, rng())
    np.testing.assert_allclose(seen, advice.agreement_rates(0.9, 0.5), atol=0.004)


def test_B3_1_muc_thoi_phong_chi_phu_thuoc_bang_chung_bi_giau():
    q, n = 0.6, 20
    for k in range(n + 1):
        single = [q / (1 - q)] * k + [(1 - q) / q] * (n - k)
        full = advice.full_evidence_ratio(k, n, q)
        assert full == pytest.approx(math.prod(single))
        inflation = advice.one_sided_ratio(k, q) / full
        assert inflation == pytest.approx((q / (1 - q)) ** (n - k))


def test_C3_1_khong_phan_biet_thi_khong_co_thong_tin():
    prior = [0.2, 0.3, 0.5]
    assert belief.expected_information(prior, [[0.7, 0.2, 0.1]] * 3) == pytest.approx(0, abs=1e-12)
    r = rng()
    for _ in range(50):
        table = r.dirichlet([1, 1, 1], size=3)
        assert belief.expected_information(prior, table) > 0
    # Giả thuyết có tiên nghiệm bằng 0 không được tính
    table = [[0.7, 0.3], [0.7, 0.3], [0.1, 0.9]]
    assert belief.expected_information([0.5, 0.5, 0], table) == pytest.approx(0, abs=1e-12)


def test_C4_1_chon_theo_tong_tao_tuong_quan_am():
    r = rng(1)
    x, y = r.normal(size=(2, 1_000_000))
    s = x + y
    for keep in (0.5, 0.1, 0.01):
        chosen = s > np.quantile(s, 1 - keep)
        v = s[chosen].var() / s.var()
        seen = np.corrcoef(x[chosen], y[chosen])[0, 1]
        assert v < 1
        assert seen == pytest.approx((v - 1) / (v + 1), abs=0.01)


def test_C5_1_it_nhat_mot_duong_tinh_gia():
    r = rng(2)
    for k in (1, 5, 14):
        p = r.random((200_000, k))
        seen = (p < 0.05).any(1).mean()
        assert seen == pytest.approx(forking.any_false_positive(k), abs=0.004)
        assert forking.any_false_positive(k) <= k * 0.05 + 1e-12
    # Phụ thuộc hoàn toàn vẫn không vượt k * alpha
    assert forking.any_false_positive(14) > 0.5


def test_C5_2_uoc_luong_duoc_bao_cao_vuot_nguong():
    r = rng(3)
    for delta, c in ((0.2, 0.64), (0.5, 0.7)):
        est = r.normal(delta, np.sqrt(2 / 20), 500_000)
        reported = np.abs(est[np.abs(est) > c])
        assert reported.mean() > c
        assert reported.mean() / delta > c / delta


def test_D2_1_nhieu_luot_thu_thi_de_thang():
    r = rng(4)
    for k, m in ((20, 1), (9, 3), (5, 5)):
        # Phân phối lệch: mệnh đề không cần phân phối chuẩn
        win = r.exponential(size=(200_000, k)).max(1) > r.exponential(size=(200_000, m)).max(1)
        assert win.mean() == pytest.approx(evaluation.tuning_advantage(k, m), abs=0.005)


def test_E1_1_quy_tac_so_ba():
    for n in (5, 20, 60, 300, 5000):
        bound = 1 - 0.05 ** (1 / n)
        assert advice.audit_upper_bound(n) == pytest.approx(bound)
        assert bound < 3 / n
        assert (1 - bound) ** n == pytest.approx(0.05)


def test_E2_1_tran_cua_su_dong_thuan():
    for c in (0.6, 0.8):
        for shared in (0.05, 0.3, 0.6):
            limit = advice.unanimous_ratio(2000, c, shared)
            assert limit == pytest.approx(c / (1 - c))
        assert advice.unanimous_ratio(7, c, 0) == pytest.approx((c / (1 - c)) ** 7)


def test_E3_1_p_nho_nhat_va_tinh_hop_le():
    for n in (5, 6, 8):
        assert selftrial.paired_permutation(np.arange(1, n + 1)) == pytest.approx(2 / 2**n)
    assert 2 / 2**5 > 0.05 > 2 / 2**6
    r = rng(5)
    p = np.array([selftrial.paired_permutation(r.standard_t(2, 7)) for _ in range(3000)])
    for a in (0.05, 0.1, 0.2):
        assert (p <= a).mean() <= a + 0.015


def test_lenh_dieu_chinh_nhieu():
    out = causal.confounded(200_000, rng(), effect=-0.2)
    assert out["bỏ qua"] == pytest.approx(0.3, abs=0.01)
    assert out["điều chỉnh"] == pytest.approx(-0.2, abs=0.01)
    assert brier([0.9, 0.6, 0.2], [1, 0, 0]) == pytest.approx(0.1367, abs=1e-4)
