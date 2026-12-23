"""Các con số được nêu trong bài giảng và lời giải khớp với code."""

import runpy
from pathlib import Path

import numpy as np
import pytest

from scithink import advice, belief, calibration, evaluation, forking, references, selftrial, wason
from scithink.causal import collider, slope

ROOT = Path(__file__).resolve().parents[1]


def rng(seed: int = 0):
    return np.random.default_rng(seed)


def case(name: str) -> dict:
    return runpy.run_path(str(ROOT / "ho-so" / name))


def test_bang_ti_le_nen():
    table = {(0.5, 0.8): 0.94, (0.1, 0.8): 0.64, (0.1, 0.2): 0.31, (0.01, 0.8): 0.14}
    for (prior, power), value in table.items():
        assert belief.positive_predictive_value(prior, power) == pytest.approx(value, abs=0.005)


def test_bang_ninh_theo_va_dong_thuan():
    for s, value in {0: 9, 0.2: 3.29, 0.5: 1.73, 0.8: 1.2}.items():
        assert advice.agree_ratio(0.9, s) == pytest.approx(value, abs=0.006)
    table = {(3, 0.3): 9.1, (3, 0.6): 5.6, (10, 0.3): 5.3, (10, 0.6): 4.4}
    for (k, shared), value in table.items():
        assert advice.unanimous_ratio(k, 0.8, shared) == pytest.approx(value, abs=0.06)
    best = {}
    for shared in (0.1, 0.3):
        ratios = [advice.unanimous_ratio(k, 0.8, shared) for k in range(1, 50)]
        best[shared] = 1 + int(np.argmax(ratios))
    assert best == {0.1: 4, 0.3: 3}
    assert advice.one_sided_ratio(10, 0.6) == pytest.approx(57.7, abs=0.1)


def test_bang_luc_va_thoi_phong():
    table = [(0.2, 20, 0.10, 3.8), (0.5, 20, 0.34, 1.7), (0.5, 64, 0.80, 1.1)]
    for effect, n, power, ratio in table:
        out = forking.winners_curse(effect, n, 40_000, rng())
        assert out["power"] == pytest.approx(power, abs=0.01)
        assert out["exaggeration"] == pytest.approx(ratio, abs=0.06)
        assert forking.two_sample_power(effect, n) == pytest.approx(power, abs=0.01)
    assert forking.two_sample_power(0.3, 176) >= 0.8 > forking.two_sample_power(0.3, 174)


def test_loi_re_phan_tich():
    values = list(forking.flexible_analysis(20_000, rng()).values())
    np.testing.assert_allclose(values, [0.05, 0.096, 0.208, 0.307], atol=0.01)


def test_ro_ri_du_lieu():
    wrong, right = [], []
    for seed in range(25):
        x, y = evaluation.noise_dataset(50, 5000, rng(seed))
        wrong.append(evaluation.cross_validate(x, y, 20, 5, False, rng(seed)))
        right.append(evaluation.cross_validate(x, y, 20, 5, True, rng(seed)))
    assert np.mean(wrong) == pytest.approx(0.965, abs=0.02)
    assert 0.38 < np.mean(right) < 0.55
    assert evaluation.expected_best(20, 1, 100_000, rng()) == pytest.approx(1.87, abs=0.02)
    assert evaluation.expected_best(5, 1, 100_000, rng()) == pytest.approx(1.16, abs=0.02)


def test_tuong_quan_do_chon_mau():
    for keep, value in {0.5: -0.47, 0.1: -0.71, 0.01: -0.82}.items():
        seen = collider(1_000_000, rng(), keep)["chỉ bản được nhận"]
        assert seen == pytest.approx(value, abs=0.015)


def test_soat_mau_va_thu_nghiem_mot_nguoi():
    for n, value in {20: 0.139, 30: 0.095, 60: 0.049, 100: 0.030, 300: 0.010}.items():
        assert advice.audit_upper_bound(n) == pytest.approx(value, abs=6e-4)
    assert advice.audit_upper_bound(149) < 0.02 < advice.audit_upper_bound(148)
    assert advice.audit_upper_bound(50, 2) == pytest.approx(0.12, abs=0.002)
    assert advice.residual_error(0.05, 0.2, 0.7) == pytest.approx(0.043)
    assert selftrial.paired_permutation([1, 2, 3, 4, 5, -0.1]) == pytest.approx(0.0625)
    assert selftrial.paired_power(0.8, 12, 3000, rng()) == pytest.approx(0.71, abs=0.03)
    assert selftrial.paired_power(0.8, 8, 3000, rng()) == pytest.approx(0.48, abs=0.03)


def test_lich_tu_thu_nghiem():
    plan = selftrial.schedule(200, 1)
    assert plan == selftrial.schedule(200, 1)
    assert all(set(pair) == {"AI", "không AI"} for pair in plan)
    assert 70 < sum(pair[0] == "AI" for pair in plan) < 130


def test_ho_so_1_va_2():
    gene = case("hs1_dac_trung_gen.py")["bao_cao"]
    assert gene(0) == pytest.approx(0.96)
    new = case("hs2_phuong_phap_moi.py")["bao_cao"]
    assert 100 * (new(0)[0] - new(0)[1]) == pytest.approx(3.7)
    runs = np.array([new(seed) for seed in range(2000)])
    assert (runs[:, 0] - runs[:, 1]).mean() == pytest.approx(0.030, abs=0.002)
    assert (runs[:, 0] > runs[:, 1]).mean() == pytest.approx(0.95, abs=0.02)


def test_ho_so_3_va_4():
    survey = case("hs3_cong_cu_ai.py")
    r, p = survey["bao_cao"](0)
    assert r > 0.4 and p < 1e-15
    d = survey["khao_sat"](0)
    assert slope(d["so_bai"], d["gio_dung_ai"]) == pytest.approx(0.19, abs=0.005)
    adjusted = slope(d["so_bai"], d["gio_dung_ai"], d["nam_thu"])
    assert adjusted == pytest.approx(-0.04, abs=0.005)
    truth, votes = case("hs4_hoi_dong_ai.py")["phieu"](0)
    agreed = votes.all(1)
    assert (agreed.sum(), (~truth[agreed]).sum()) == (370, 42)


def test_so_du_doan(tmp_path, capsys):
    log = tmp_path / "so.csv"
    log.write_text("ngay,du_doan,xac_suat,ket_qua\na,b,0.8,1\na,b,0.6,0\na,b,0.7,\n")
    assert calibration.read_log(str(log)) == ([0.8, 0.6], [1, 0])
    calibration.main([str(log)])
    assert "Brier: 0.200" in capsys.readouterr().out
    r = rng()
    prob = r.choice([0.1, 0.4, 0.9], 5000)
    outcome = r.random(5000) < prob
    parts = calibration.decomposition(prob, outcome)
    total = parts["hiệu chuẩn"] - parts["phân giải"] + parts["bất định"]
    assert total == pytest.approx(calibration.brier(prob, outcome))


def test_tro_choi_wason():
    assert all(wason.fits(rule, (2, 4, 6)) for rule in wason.RULES)
    assert not wason.fits(1, (6, 4, 2))
    assert wason.fits(1, (1, 50, 1000)) and not wason.fits(3, (1, 50, 1000))


def test_doc_ma_tai_lieu():
    row = "| A | Neutrino | [10.1007/JHEP10(2012)093](https://doi.org/10.1007/JHEP10(2012)093) |"
    assert references.identifier(row) == ("doi", "10.1007/JHEP10(2012)093")
    assert references.identifier("| x | arXiv cond-mat/0212043 |") == ("arxiv", "cond-mat/0212043")
    assert references.identifier("| không có mã |") is None
    title = "Generative AI without guardrails can harm learning: Evidence from high school"
    assert references.coverage(title, "| Generative AI without guardrails can harm learning |") == 1
    wrong = references.verdict("| Strong Inference |", "x", "Protein Kinase Inhibitors", [])
    assert not wrong[0] and "SAI BÀI" in wrong[1]
    assert "KHÔNG TỒN TẠI" in references.verdict("| x |", "x", None, [])[1]


def test_ket_luan_sai_dau():
    wrong = forking.winners_curse(0.2, 20, 200_000, rng())["wrong_sign"]
    assert wrong == pytest.approx(0.053, abs=0.004)


def test_hoi_dong_ai_tren_nhieu_seed():
    votes = case("hs4_hoi_dong_ai.py")["phieu"]
    agreed = wrong = 0
    for seed in range(400):
        truth, vote = votes(seed)
        chosen = vote.all(1)
        agreed += chosen.sum()
        wrong += (~truth[chosen]).sum()
    assert wrong / agreed == pytest.approx(0.09, abs=0.004)


def test_lac_quan_do_chon_tren_tap_test():
    r = rng()
    for n, points in {200: 4.8, 1000: 2.2, 5000: 1.0}.items():
        best = r.binomial(n, 0.8, (20_000, 15)).max(1).mean() / n
        assert 100 * (best - 0.8) == pytest.approx(points, abs=0.06)


def test_go_loi_mot_phia_tao_hieu_ung_gia():
    r = rng()
    n = 400_000
    bug = (r.random(n) < 0.2) * r.choice([-3, 3], n)
    seen, clean = r.normal(size=n) + bug, r.normal(size=n)
    one_sided = np.where((seen < 0) & (bug != 0), clean, seen)
    symmetric = np.where(bug != 0, clean, seen)
    assert one_sided.mean() == pytest.approx(0.30, abs=0.01)
    assert symmetric.mean() == pytest.approx(0, abs=0.01)
    hard = r.normal(0, 10, (n, 2))
    assert np.abs(hard[:, 0] - hard[:, 1]).mean() == pytest.approx(11.3, abs=0.1)


def test_cong_cu_tra_cuu_bao_loi_khi_khong_doc_duoc_gi(tmp_path, capsys):
    source = tmp_path / "danh-muc.bib"
    source.write_text("@article{a, doi = {10.1000/xyz}}\n")
    assert references.check(str(source)) != 0
    assert "Không đọc được mục nào" in capsys.readouterr().out
