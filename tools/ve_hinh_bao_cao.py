"""Vẽ hình 3.1, 3.2, 3.3, 4.1, 4.3, 4.4 và công thức (3-6) của báo cáo. Chạy: python tools/ve_hinh_bao_cao.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 12})
RA = Path(__file__).resolve().parent.parent / "results/local_gpu/hinh"
DEN = "#222222"


def hop(ax, x, y, w, h, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1", fc="white", ec=DEN, lw=1.1, ls=ls))


def o_chu(ax, x, y, w, h, tieu_de, dong=(), ls="-"):
    """Hộp có tiêu đề in đậm và vài dòng mô tả, căn giữa."""
    hop(ax, x, y, w, h, ls)
    n = len(dong)
    ax.text(x + w / 2, y + h / 2 + 2.1 * n, tieu_de, fontsize=12.5, weight="bold", ha="center", va="center", color=DEN)
    for i, d in enumerate(dong):
        ax.text(x + w / 2, y + h / 2 + 2.1 * n - 4.2 * (i + 1), d, fontsize=11.5, ha="center", va="center", color=DEN)


def mui_ten(ax, x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops={"arrowstyle": "-|>", "color": DEN, "lw": 1.1, "shrinkA": 0, "shrinkB": 0})


def khung(cao):
    fig, ax = plt.subplots(figsize=(6.1, cao))
    ax.set_position([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, cao / 6.1 * 100); ax.axis("off")
    return fig, ax


def cong_thuc_3_6():
    """Trích dẫn đúng: tập được dẫn phải BẰNG tập gold, đúng như `toan_phan` ở eval/cham_trich_dan.py."""
    with plt.rc_context({"font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif"}):
        fig = plt.figure(figsize=(6.3, 0.62))
        fig.text(0.5, 0.5, r"$\mathrm{Acc}_{cite}=\dfrac{1}{|Q|}\sum_{q\in Q}\mathbf{1}\left[\mathrm{gold}(q)=\mathrm{cite}(a_q)\right]$",
                 fontsize=13, ha="center", va="center", color=DEN)
        fig.text(0.99, 0.5, "(3-6)", fontsize=13, ha="right", va="center", color=DEN)
        fig.savefig(RA / "bao_cao_cong_thuc_3_6.png", dpi=300)
        plt.close(fig)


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


def hinh_4_1():
    """Truy hồi của A, C, D, B trên 110 câu, tính thẳng từ chi_tiet_cau.jsonl."""
    rows = [json.loads(x) for x in open(RA.parent / "chi_tiet_cau.jsonl", encoding="utf-8")]
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    for j, (k, ten) in enumerate((("R@5", "Recall@5"), ("R@1200t", "Recall@1200 từ"), ("MRR", "MRR"))):
        for i, pp in enumerate("ACDB"):
            v = [r[k] for r in rows if r["bo"] == "chinh" and r["pp"] == pp]
            m = sum(v) / len(v)
            mau = ("#2d5c88", "#6a8fb5", "#a9bfd6") if pp == "B" else ("#595959", "#8c8c8c", "#bdbdbd")
            ax.bar(i + (j - 1) * .26, m, .26, color=mau[j], label=ten if i == 0 else None)
            ax.text(i + (j - 1) * .26, m + .012, f"{m:.3f}".replace(".", ","), ha="center", fontsize=9.5)
    ax.set_xticks(range(4), ["A\ncố định", "C\ndấu câu", "D\nngữ nghĩa", "B\ncấu trúc"])
    ax.set_yticks([0, .2, .4, .6, .8], ["0,0", "0,2", "0,4", "0,6", "0,8"])
    ax.set_ylim(0, 1); ax.set_ylabel("giá trị"); ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncols=3, loc="upper left", fontsize=10)
    fig.tight_layout(); fig.savefig(RA / "bao_cao_hinh_4_1.png", dpi=200); plt.close(fig)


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


def hinh_3_3():
    """Sơ đồ xử lý của phương án E (chunking/hybrid.py)."""
    cao = 6.15
    fig, ax = khung(cao)
    H = cao / 6.1 * 100
    y = H - 11
    o_chu(ax, 15, y, 70, 9, "Đơn vị pháp lý sau ba tầng của B", ["(Điều, khoản hoặc điểm)"])
    mui_ten(ax, 50, y, 50, y - 5)
    y -= 15
    o_chu(ax, 25, y, 50, 10, "Dài hơn 350 từ?")
    ax.plot([25, 12], [y + 5, y + 5], color=DEN, lw=1.1); mui_ten(ax, 12, y + 5, 12, y - 55)
    ax.text(17, y + 7.2, "không", fontsize=11.5, style="italic", ha="center", color=DEN)
    mui_ten(ax, 50, y, 50, y - 5)
    ax.text(53, y - 2.6, "có", fontsize=11.5, style="italic", va="center", color=DEN)
    y -= 16
    o_chu(ax, 22, y, 70, 11, "Tách câu, nhúng cụm 3 câu quanh mỗi câu", ["tính khoảng cách cosine giữa hai cụm liền kề"])
    mui_ten(ax, 57, y, 57, y - 5)
    y -= 18
    o_chu(ax, 22, y, 70, 13, "Cắt ở chỗ khoảng cách vượt phân vị p", ["phân vị tính trong đơn vị đang cắt,", "câu bản lề thuộc mảnh trên hoặc mảnh dưới"])
    mui_ten(ax, 57, y, 57, y - 5)
    y -= 16
    o_chu(ax, 22, y, 70, 11, "Mảnh quá dài tách tiếp, mảnh quá ngắn gộp lại", ["không mảnh nào vượt ra ngoài khoản, điểm"])
    mui_ten(ax, 57, y, 57, y - 5)
    y -= 22
    o_chu(ax, 5, y, 90, 17, "Ghép chunk", ["tiền tố: số hiệu, Điều, khoản, điểm", "+ câu dẫn của Điều, khoản cha (công tắc lặp câu dẫn)",
                                            "+ nhãn \"phần i/n\" (công tắc nhãn mảnh)"])
    fig.savefig(RA / "bao_cao_hinh_3_3.png", dpi=200); plt.close(fig)


def hinh_4_4():
    """Xử lý dẫn chiếu và hiệu lực: nét liền là phần đồ án đã cài, nét đứt là phần đề xuất chưa cài."""
    cao = 6.5
    fig, ax = khung(cao)
    H = cao / 6.1 * 100
    y = H - 10
    o_chu(ax, 20, y, 60, 8, "Câu hỏi")
    mui_ten(ax, 50, y, 50, y - 5)
    y -= 15
    o_chu(ax, 15, y, 70, 10, "Truy hồi chunk theo Điều, khoản", ["tiền tố mang số hiệu, Điều, khoản"])
    mui_ten(ax, 50, y, 50, y - 5)
    y -= 17
    o_chu(ax, 10, y - 2, 80, 14, "Lọc theo hiệu lực", ["ngày ban hành, ngày hiệu lực, trạng thái; ưu tiên bản hợp nhất,", "bỏ hoặc hạ hạng bản đã hết hiệu lực"], ls="--")
    y -= 2
    mui_ten(ax, 50, y, 50, y - 5)
    y -= 19
    o_chu(ax, 10, y, 80, 14, "Theo dẫn chiếu", ["dò \"khoản x Điều y\", \"Điều y của văn bản số z\";", "kéo đơn vị đích vào ngữ cảnh (E3, một bước)"])
    mui_ten(ax, 50, y, 50, y - 5)
    y -= 15
    o_chu(ax, 20, y, 60, 10, "Mọi căn cứ còn hiệu lực?", ls="--")
    for x, t, m, ch_ in ((3, "Trả lời kèm trích dẫn", "có", 30), (52, "Trả lời kèm cảnh báo", "không rõ hoặc không", 74)):
        mui_ten(ax, ch_, y, ch_, y - 7)
        ax.text(ch_ + 1.5, y - 3.3, m, fontsize=11, style="italic", va="center", color=DEN)
        o_chu(ax, x, y - 19, 45, 12, t, [] if x == 3 else ["chưa xác định được hiệu lực"], ls="-" if x == 3 else "--")
    ax.text(50, 2, "Nét liền: đã cài trong đồ án.  Nét đứt: đề xuất, chưa cài.", fontsize=11, ha="center", color=DEN)
    fig.savefig(RA / "bao_cao_hinh_4_4.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    hinh_3_1(); hinh_3_2(); hinh_3_3(); hinh_4_1(); hinh_4_3(); hinh_4_4(); cong_thuc_3_6()
