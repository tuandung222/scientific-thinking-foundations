"""Vẽ các hình trong giáo trình. Chạy: ``uv run python scripts/ve_hinh.py``."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from scithink.advice import agree_ratio, unanimous_ratio
from scithink.causal import collider
from scithink.evaluation import cross_validate, noise_dataset
from scithink.forking import flexible_analysis, two_sample_power, winners_curse

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update(
    {
        "svg.hashsalt": "scithink",
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 10.5,
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#bbbbbb",
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "lines.linewidth": 2,
        "lines.solid_capstyle": "round",
        "legend.frameon": False,
    }
)


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def agreement() -> None:
    fig, ax = plt.subplots(figsize=(7, 3.6))
    s = np.linspace(0, 1, 200)
    for c, color in ((0.9, BLUE), (0.8, ORANGE), (0.7, AQUA)):
        y = [agree_ratio(c, v) for v in s]
        ax.plot(s, y, color=color, label=f"{c:.0%} số lần")
    ax.axhline(1, color=MUTED, lw=1.5, ls=(0, (6, 4)))
    ax.text(1, 0.86, "1 = không có thông tin", ha="right", va="top", fontsize=9, color=MUTED)
    ax.set(xlabel="mức nịnh theo s", ylim=(0, 10), xlim=(0, 1))
    ax.legend(loc="upper right", title="trợ lý tự phán đoán đúng")
    ax.set_ylabel("tỉ số khả dĩ của câu “bạn đúng”")
    save(fig, "b2-dong-y")


def collider_plot() -> None:
    d = collider(3000, np.random.default_rng(1))
    big = collider(400_000, np.random.default_rng(1))
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    keep = d["accepted"]
    ax.scatter(d["novelty"][~keep], d["rigor"][~keep], s=9, color="#c9c9c9", label="bị từ chối")
    ax.scatter(d["novelty"][keep], d["rigor"][keep], s=13, color=BLUE, label="được nhận")
    ax.set(xlabel="tính mới (chuẩn hóa)", ylabel="độ chặt chẽ (chuẩn hóa)", aspect="equal")
    ax.set_title(
        f"Tương quan: mọi bản thảo {big['mọi bản thảo']:.2f}, "
        f"bản được nhận {big['chỉ bản được nhận']:.2f}".replace("-0.00", "0.00")
    )
    ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), markerscale=2)
    save(fig, "c4-va-cham")


def forking() -> None:
    result = flexible_analysis(40_000, np.random.default_rng(0))
    names, values = list(result), [100 * v for v in result.values()]
    fig, ax = plt.subplots(figsize=(7, 2.5))
    ax.barh(names, values, color=BLUE, height=0.55)
    for i, v in enumerate(values):
        ax.text(v + 0.5, i, f"{v:.0f}%", va="center")
    ax.axvline(5, color=MUTED, lw=1.5, ls=(0, (6, 4)))
    ax.invert_yaxis()
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.set(xlabel="tỉ lệ dương tính giả trên dữ liệu nhiễu (%), mức danh nghĩa 5%", xlim=(0, 36))
    save(fig, "c5-loi-re")


def curse() -> None:
    fig, ax = plt.subplots(figsize=(7, 3.6))
    rng = np.random.default_rng(0)
    for effect, color in ((0.2, BLUE), (0.5, ORANGE)):
        power, ratio = [], []
        for n in np.unique(np.geomspace(8, 900 if effect == 0.2 else 150, 12).astype(int)):
            power.append(two_sample_power(effect, n))
            ratio.append(winners_curse(effect, n, 12_000, rng)["exaggeration"])
        ax.plot(100 * np.array(power), ratio, "o-", ms=5, color=color,
                label=f"hiệu ứng thật d = {effect}")  # fmt: skip
    ax.axhline(1, color=MUTED, lw=1.5, ls=(0, (6, 4)))
    ax.set(xlabel="lực thống kê (%)", ylim=(0, None))
    ax.set_ylabel("ước lượng / hiệu ứng thật")
    ax.legend(loc="upper right")
    save(fig, "c5-thoi-phong")


def leakage() -> None:
    wrong, right = [], []
    for seed in range(200):
        x, y = noise_dataset(50, 5000, np.random.default_rng(seed))
        wrong.append(cross_validate(x, y, 20, 5, False, np.random.default_rng(seed)))
        right.append(cross_validate(x, y, 20, 5, True, np.random.default_rng(seed)))
    fig, ax = plt.subplots(figsize=(7, 3.0))
    bins = np.arange(19, 102, 2)
    ax.hist(100 * np.array(right), bins=bins, color=BLUE, rwidth=0.88,
            label="chọn đặc trưng trong từng fold")  # fmt: skip
    ax.hist(100 * np.array(wrong), bins=bins, color=ORANGE, rwidth=0.88,
            label="chọn đặc trưng trên toàn bộ dữ liệu")  # fmt: skip
    ax.axvline(50, color=MUTED, lw=1.5, ls=(0, (6, 4)))
    ax.set(xlabel="độ chính xác kiểm định chéo (%), dữ liệu nhiễu thuần túy", xlim=(18, 102))
    ax.set_ylabel("số bộ dữ liệu")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=2)
    save(fig, "d2-ro-ri")


def unanimity() -> None:
    fig, ax = plt.subplots(figsize=(7, 3.6))
    k = np.arange(1, 21)
    for shared, color in ((0.0, AQUA), (0.1, ORANGE), (0.6, BLUE)):
        y = [unanimous_ratio(n, 0.8, shared) for n in k]
        ax.plot(k, y, color=color, marker="o", ms=4, label=f"phần dùng chung {shared:.0%}")
    ax.set(yscale="log", ylim=(1, 2000), xlim=(0.5, 20.5), xticks=[1, 5, 10, 15, 20])
    ax.set_xlabel("số mô hình cùng nói “đúng”")
    ax.set_ylabel("tỉ số khả dĩ (thang log)")
    ax.legend(loc="upper right")
    save(fig, "e2-nhat-tri")


if __name__ == "__main__":
    for draw in (agreement, collider_plot, forking, curse, leakage, unanimity):
        draw()
    print("Đã vẽ:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
