"""Vẽ hình 3.1, 3.2 và 4.3 của báo cáo. Chạy: python tools/ve_hinh_bao_cao.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 12})
RA = Path(__file__).resolve().parent.parent / "results/local_gpu/hinh"
DEN = "#222222"


def hop(ax, x, y, w, h):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1", fc="white", ec=DEN, lw=1.1))


def mui_ten(ax, x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops={"arrowstyle": "-|>", "color": DEN, "lw": 1.1, "shrinkA": 0, "shrinkB": 0})


def khung(cao):
    fig, ax = plt.subplots(figsize=(6.1, cao))
    ax.set_position([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, cao / 6.1 * 100); ax.axis("off")
    return fig, ax


def hinh_3_1():
    o = [("Thu thập và chuẩn hóa", "80 văn bản từ vbpl.vn thành văn bản sạch"),
         ("Phân chia", "cắt văn bản thành chunk theo từng phương pháp"),
         ("Lập chỉ mục", "chuyển chunk thành vector bằng halong_embedding"),
         ("Truy hồi", "lấy các chunk gần câu hỏi nhất, tối đa 1.200 từ"),
         ("Sinh câu trả lời", "Qwen3-4B-Instruct viết câu trả lời kèm trích dẫn"),
         ("Đánh giá", "so chunk truy hồi và câu trả lời với đáp án tham chiếu")]
    fig, ax = khung(6.1)
    for i, (t, m) in enumerate(o):
        y = 100 - 1 - 11.5 - i * 17.2
        hop(ax, 10, y, 80, 11.5)
        ax.text(16, y + 5.75, str(i + 1), fontsize=16, weight="bold", ha="center", va="center", color=DEN)
        ax.text(22, y + 7.9, t, fontsize=13.5, weight="bold", va="center", color=DEN)
        ax.text(22, y + 3.5, m, fontsize=12, va="center", color=DEN)
        if i < 5:
            mui_ten(ax, 50, y, 50, y - 5.7)
    fig.savefig(RA / "bao_cao_hinh_3_1.png", dpi=200); plt.close(fig)


def hinh_3_2():
    fig, ax = khung(4.37)
    H = 4.37 / 6.1 * 100
    o = [("Tầng 1", "Tách văn bản theo Điều"), ("Tầng 2", "Điều dài hơn 350 từ thì tách theo khoản"),
         ("Tầng 3", "Khoản dài hơn 350 từ thì tách theo điểm")]
    for i, (t, m) in enumerate(o):
        y = H - 1 - 9 - i * 14
        hop(ax, 10, y, 80, 9)
        ax.text(15, y + 4.5, t, fontsize=13, weight="bold", va="center", color=DEN)
        ax.text(32, y + 4.5, m, fontsize=12.5, va="center", color=DEN)
        if i < 2:
            mui_ten(ax, 50, y, 50, y - 5)
    ax.text(50, y - 4.2, "Đơn vị vẫn dài hơn 350 từ", fontsize=12, style="italic", ha="center", va="center", color=DEN)
    d = y - 11.5 - 9
    for x, t, m in ((10, "Phương pháp B", "cắt cửa sổ cố định 300 từ"), (52, "Phương pháp E", "chia ngữ nghĩa trong khoản")):
        hop(ax, x, d - 2, 38, 11)
        ax.text(x + 19, d + 5.8, t, fontsize=13, weight="bold", ha="center", va="center", color=DEN)
        ax.text(x + 19, d + 1.2, m, fontsize=12, ha="center", va="center", color=DEN)
        mui_ten(ax, x + 19, y, x + 19, d + 9)
    fig.savefig(RA / "bao_cao_hinh_3_2.png", dpi=200); plt.close(fig)


def hinh_4_3():
    """MRR lấy từ bảng 4.7 của báo cáo."""
    ten = ["B", "E đầy đủ", "E bỏ lặp câu dẫn khoản", "E bỏ chia ngữ nghĩa", "E chỉ chia ngữ nghĩa"]
    so = [("15 câu mất câu dẫn", [.683, .433, .650, .433, .683]), ("21 câu đơn vị dài", [.379, .505, .505, .417, .474])]
    fig, axs = plt.subplots(1, 2, figsize=(6.1, 2.83), sharey=True, sharex=True)
    for ax, (td, v) in zip(axs, so):
        b = ax.barh(range(5), v, color=["#2b5c8a"] + ["#6b6b6b"] * 4, height=.62)
        for r, x in zip(b, v):
            ax.text(x - .015, r.get_y() + r.get_height() / 2, f"{x:.3f}".replace(".", ","), va="center", ha="right", color="white", weight="bold", fontsize=11)
        ax.axvline(v[0], color="#2b5c8a", ls="--", lw=1, zorder=0)
        ax.set_title(td, fontsize=12, weight="bold"); ax.set_xlim(0, .85); ax.set_xlabel("MRR")
        ax.set_xticks([0, .2, .4, .6, .8], ["0", "0,2", "0,4", "0,6", "0,8"])
        ax.set_yticks(range(5), ten); ax.spines[["top", "right"]].set_visible(False)
    axs[0].invert_yaxis()
    fig.tight_layout(); fig.savefig(RA / "bao_cao_hinh_4_3.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    hinh_3_1(); hinh_3_2(); hinh_4_3()
