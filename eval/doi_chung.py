"""Đối chứng tiền tố nhãn — tách hai nguồn lợi thế của B ở TẦNG TRUY HỒI.

    python -m eval.doi_chung          # ghi results/doi_chung_tien_to.{csv,md}

B khác A ở HAI thứ cùng lúc: ranh giới cắt bám Điều/khoản/điểm, và tiền tố nhãn gắn vào mỗi chunk.
Ba chỉ mục đối chứng tách hai trục đó ra:

    A      A_s0       cửa sổ cố định 300 từ      không tiền tố
    A_H    A_H_s0     cửa sổ cố định 300 từ      có tiền tố phân cấp
    A+     Acong_s0   cửa sổ cố định 300 từ      có tiền tố [Số hiệu] [Trích yếu]
    B−     Btru_s0    Điều → khoản → điểm        không tiền tố
    B      B_s0       Điều → khoản → điểm        có tiền tố phân cấp

Chỉ chấm TẦNG TRUY HỒI: không cần bộ bóc trích dẫn, không gọi mô hình sinh. Ba chỉ mục đối chứng
chưa có câu trả lời sinh ra nên tầng trích xuất của chúng vẫn chưa đo.

Chốt chặn chỉ mục chạy trước. Kiểm soát dựng sẵn: A và B phải chấm lại ra đúng số đã có trong
`results/local_gpu/metrics_truy_hoi.csv` (A R@5 = 0,6909; B R@5 = 0,7909); lệch là thoát mã 1 và
KHÔNG ghi tệp nào.

Đặt `KET_QUA_DIR` để ghi ra thư mục khác, không đụng số gốc.
"""
import argparse
import csv
import json
import sys
import time

import cau_hinh as ch
from chunking.base import nap_van_ban
from eval import cham, don_vi
from eval.chay_truy_hoi import DO_DO, _gom, chay_bo
from rag.kiem_chi_muc import chot_chan

PP = [("A", "A_s0"), ("A_H", "A_H_s0"), ("A+", "Acong_s0"), ("B−", "Btru_s0"), ("B", "B_s0")]
KIEM_SOAT = {"A": 0.6909, "B": 0.7909}      # R@5 trên "tất cả"
SAI_SO = 5e-4
CAU_HOI = ch.GOC / "eval/questions.jsonl"
CSV_RA = ch.RESULTS / "doi_chung_tien_to.csv"
MD_RA = ch.RESULTS / "doi_chung_tien_to.md"
JSONL_RA = ch.RESULTS / "doi_chung_tien_to.jsonl"

# (biến, kiểm soát, ý nghĩa) — mỗi dòng đổi ĐÚNG MỘT trục, trừ hai dòng cuối
CAP_HIEU = [
    ("A_H", "A", "thêm tiền tố phân cấp vào cửa sổ cố định"),
    ("A+", "A", "thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định"),
    ("B−", "A", "đổi sang ranh giới Điều/khoản, **không** tiền tố"),
    ("B", "B−", "thêm tiền tố vào chunk đã cắt theo cấu trúc"),
    ("B", "A_H", "đổi ranh giới, giữ nguyên việc có tiền tố"),
    ("B", "A", "cả hai thay đổi cùng lúc"),
]


def _f4(x: float) -> str:
    return f"{x:.4f}".replace(".", ",")


def _hieu_txt(dong: list[dict], b: str, a: str, tap: str, do_do: str) -> str:
    for r in dong:
        if r["loai_dong"] == "hieu" and r["pp"] == f"{b} − {a}" and r["tap"] == tap and r["do_do"] == do_do:
            lo, hi = r["ci_duoi"], r["ci_tren"]
            s = f"{r['gia_tri']:+.4f} [{lo:+.4f}; {hi:+.4f}]".replace(".", ",")
            return s + (" **(CI chứa 0)**" if lo <= 0 <= hi else "")
    return "chưa đo"


def main() -> None:
    argparse.ArgumentParser(description=__doc__,
                            formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    t0 = time.monotonic()
    chot_chan([i for _, i in PP])

    docs = nap_van_ban()
    van_ban = {d.doc_id: d.text for d in docs}
    so_hieu = {d.doc_id: d.so_hieu for d in docs}
    cap = cham.doc_cap()
    can = {d.doc_id for d in docs if d.so_hieu in cap}
    dv = {}
    for d in docs:
        if d.doc_id in can:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    print(f"văn bản {len(docs)} | đơn vị cho {len(dv)} văn bản có cặp tương đương", flush=True)

    chinh = [json.loads(l) for l in open(CAU_HOI, encoding="utf-8") if l.strip()]
    print(f"bộ chính {len(chinh)} câu\n— chấm —", flush=True)
    diem, _ = chay_bo(chinh, PP, van_ban, so_hieu, dv, cap)

    print("\n— kiểm soát —", flush=True)
    hong = []
    for ten, mong in KIEM_SOAT.items():
        thuc = sum(diem[ten]["R@5"]) / len(chinh)
        ok = abs(thuc - mong) < SAI_SO
        print(f"  {ten}: R@5 = {thuc:.4f}, mong đợi {mong:.4f} → {'KHỚP' if ok else 'LỆCH'}")
        if not ok:
            hong.append(ten)
    if hong:
        sys.exit(f"DỪNG: kiểm soát lệch ở {hong}. Không ghi tệp nào.")

    tap = {"tất cả": list(range(len(chinh)))}
    for g in sorted({x["loai"] for x in chinh}):
        tap[f"nhóm {g}"] = [i for i, x in enumerate(chinh) if x["loai"] == g]
    tap["gold trung lập"] = [i for i, x in enumerate(chinh) if x.get("trung_lap")]
    tap["gold trùng ranh giới"] = [i for i, x in enumerate(chinh) if not x.get("trung_lap")]
    nhom = [x["loai"] for x in chinh]

    dong: list[dict] = []
    for tn, idx in tap.items():
        for ten, _ in PP:
            g = _gom(diem[ten], idx)
            for d in DO_DO:
                dong.append({"loai_dong": "diem", "bo": "chinh", "pp": ten, "tap": tn, "n": len(idx),
                             "do_do": d, "gia_tri": round(g[d], 4), "ci_duoi": "", "ci_tren": ""})
    for tn, idx in tap.items():
        nh = [nhom[i] for i in idx]
        for b, a, _y in CAP_HIEU:
            for d in DO_DO:
                va = [diem[a][d][i] for i in idx]
                vb = [diem[b][d][i] for i in idx]
                h, lo, hi = cham.bootstrap_hieu(va, vb, nhom=nh, lan=1000, seed=2026)
                dong.append({"loai_dong": "hieu", "bo": "chinh", "pp": f"{b} − {a}", "tap": tn,
                             "n": len(idx), "do_do": d, "gia_tri": round(h, 4),
                             "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)})

    CSV_RA.parent.mkdir(parents=True, exist_ok=True)
    with open(CSV_RA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["loai_dong", "bo", "pp", "tap", "n", "do_do",
                                          "gia_tri", "ci_duoi", "ci_tren"])
        w.writeheader()
        w.writerows(dong)

    L = ["# Đối chứng tiền tố nhãn — A, A_H, A+, B−, B ở tầng truy hồi", "",
         f"Sinh bằng `python -m eval.doi_chung`, bộ chính {len(chinh)} câu, {ch.K_UNG_VIEN} ứng viên, "
         "τ = 0,5, bootstrap ghép cặp 95% (1.000 lần, phân tầng theo nhóm câu hỏi); **đậm** = khoảng "
         "tin cậy chứa 0. **Chỉ tầng truy hồi** — ba chỉ mục đối chứng chưa có câu trả lời sinh ra nên "
         "tầng trích xuất của chúng vẫn **chưa đo**.", "",
         "Năm cấu hình, khác nhau ở hai trục — ranh giới cắt và tiền tố nhãn:", "",
         "| ký hiệu | chỉ mục | ranh giới | tiền tố |", "|---|---|---|---|",
         "| A | `A_s0` | cửa sổ cố định 300 từ | không |",
         "| A_H | `A_H_s0` | cửa sổ cố định 300 từ | có, tiền tố phân cấp |",
         "| A+ | `Acong_s0` | cửa sổ cố định 300 từ | có, `[Số hiệu] [Trích yếu]` |",
         "| B− | `Btru_s0` | Điều → khoản → điểm | không |",
         "| B | `B_s0` | Điều → khoản → điểm | có, tiền tố phân cấp |", "",
         "Kiểm soát: A và B chấm lại ra đúng số đã có trong `results/local_gpu/metrics_truy_hoi.csv`; "
         "lệch là dừng và không ghi tệp nào.", "",
         "## 1. Bộ chính", "", "| pp | R@1 | R@5 | R@1200t | MRR |", "|---|---:|---:|---:|---:|"]
    for ten, _ in PP:
        g = _gom(diem[ten], tap["tất cả"])
        L.append(f"| {ten} | {_f4(g['R@1'])} | {_f4(g['R@5'])} | {_f4(g['R@1200t'])} | {_f4(g['MRR'])} |")
    L += ["", "## 2. Tách hai trục — chỉ ở tầng truy hồi", "",
          "Mỗi dòng đổi đúng một trục, trừ dòng cuối. **In đủ cả ba mốc ngân sách**: tiền tố chiếm ngân "
          "sách từ thật (`eval/cham.py` `so_tu_doc` đếm cả tiền tố) nhưng được cộng 0 độ phủ, nên ngân "
          "sách càng chặt thì cái giá của tiền tố càng lộ.", ""]
    for d in ("R@5", "R@300t", "R@600t", "R@1200t", "MRR"):
        L += [f"**{d}**", "", "| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |", "|---|---|---|---|---|"]
        pv = {}
        for b, a, _y in CAP_HIEU:
            va = [diem[a][d][i] for i in tap["tất cả"]]
            vb = [diem[b][d][i] for i in tap["tất cả"]]
            if d != "MRR":
                pv[f"{b} − {a}"] = cham.mcnemar(va, vb)
        ho = cham.holm(pv) if pv else {}
        for b, a, y in CAP_HIEU:
            k = f"{b} − {a}"
            p = f"{pv[k]:.4f}".replace(".", ",") if k in pv else "—"
            h = f"{ho[k]:.4f}".replace(".", ",") if k in ho else "—"
            if k in ho:
                h += " ✓" if ho[k] < 0.05 else " ✗"
            L.append(f"| {k} | {y} | {_hieu_txt(dong, b, a, 'tất cả', d)} | {p} | {h} |")
        L.append("")
    L += ["McNemar chính xác hai phía trên dãy nhị phân ghép cặp (`eval/cham.py:184`), hiệu chỉnh "
          "Holm–Bonferroni cho sáu phép so của cùng một độ đo (`eval/cham.py:196`); ✓ = còn đạt 0,05 "
          "sau hiệu chỉnh. MRR không nhị phân nên không chấm McNemar.", ""]
    L += ["", "## 3. Theo tập con — R@5", "",
          "| tập | n | " + " | ".join(t for t, _ in PP) + " |",
          "|---|---:|" + "---:|" * len(PP)]
    for tn, idx in tap.items():
        L.append(f"| {tn} | {len(idx)} | " + " | ".join(_f4(_gom(diem[t], idx)["R@5"]) for t, _ in PP) + " |")
    # điểm TỪNG CÂU — để kiểm lại phân ly, McNemar, Holm mà không phải chạy lại
    with open(JSONL_RA, "w", encoding="utf-8") as f:
        for i, x in enumerate(chinh):
            for ten, _ in PP:
                f.write(json.dumps({"qid": x["qid"], "loai": x["loai"], "pp": ten,
                                    "trung_lap": bool(x.get("trung_lap")),
                                    **{d: diem[ten][d][i] for d in DO_DO}}, ensure_ascii=False) + "\n")

    def _duong(p):
        try:
            return p.resolve().relative_to(ch.GOC).as_posix()
        except ValueError:                   # KET_QUA_DIR trỏ ra ngoài gốc repo
            return p.as_posix()
    L += ["", f"Số liệu thô: `{_duong(CSV_RA)}`; điểm từng câu: `{_duong(JSONL_RA)}`. "
          f"Tổng thời gian {time.monotonic() - t0:.0f}s."]
    MD_RA.write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"\nĐã ghi:\n  {CSV_RA}\n  {MD_RA}\n({time.monotonic() - t0:.0f}s)")


if __name__ == "__main__":
    main()
