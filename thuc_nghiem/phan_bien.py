"""Các phép kiểm để trả lời phản biện (báo cáo mục 4.2, 4.3). Không thêm phương pháp mới: mọi chỉ mục đã có sẵn.

    python -m thuc_nghiem.phan_bien sinh      # 220 lượt sinh, cần llama-server (tools/chay-llm-gpu.sh)
    python -m thuc_nghiem.phan_bien cham      # → ket_qua/phan_bien_nhan.csv
    python -m thuc_nghiem.phan_bien do_nhay   # → ket_qua/phan_bien_do_nhay.csv

`sinh`/`cham` — tách ranh giới khỏi nhãn ở tầng trích dẫn: A gắn nhãn (A_H_s0) và B bỏ nhãn (Btru_s0) so với A, B.
`do_nhay` — Recall@5 khi đổi ngưỡng phủ τ và khi dời điểm bắt đầu cửa sổ của A (A_s1..A_s3).
"""
import argparse
import csv
import json

import cau_hinh as ch
from thuc_nghiem import sinh_tong as st

RA = ch.GOC / "thuc_nghiem" / "ket_qua"
TRA_LOI = RA / "phan_bien_nhan.jsonl"
BIEN = {"AH·goc": "A gắn nhãn", "BT·goc": "B bỏ nhãn"}


def sinh() -> None:
    st.CHUNK = {"AH": "A_H", "BT": "Btru"}
    st.TRA_LOI = TRA_LOI
    goc = st._cau_hoi
    st._cau_hoi = lambda: [x for x in goc() if x["bo"] == "chinh"]
    st.chay_sinh(list(BIEN))


def _chuan():
    from chunking.base import nap_van_ban
    from eval import cham as cb, don_vi
    docs = nap_van_ban()
    cap = cb.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    return {d.doc_id: d.text for d in docs}, {d.doc_id: d.so_hieu for d in docs}, dv, cap


def _cau_hoi() -> list[dict]:
    return sorted((json.loads(x) for x in open(ch.GOC / "eval/questions.jsonl") if x.strip()), key=lambda x: x["qid"])


def _ghi(ten: str, dong: list[dict]) -> None:
    with open(RA / ten, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    for d in dong:
        print(d)


def cham() -> None:
    from eval import cham as cb, cham_trich_dan as ct
    from eval.chay_truy_hoi import _td_cho
    vb, sh, dv, cap = _chuan()
    ct.nap_so_hieu_chunk(["A_s0", "A_H_s0", "Btru_s0", "B_s0"])
    Q = _cau_hoi()
    loai = {q["qid"]: q["loai"] for q in Q}
    S = {}
    for r in map(json.loads, open(TRA_LOI)):
        td = _td_cho(r["gold"], vb, sh, dv, cap, r["phien_ban"])
        for m in ("dieu", "khoan"):
            S.setdefault((BIEN[r["bien"]], m), {})[r["qid"]] = ct.cham_mot(r, m, td)["toan_phan"]
    for r in map(json.loads, open(ch.RESULTS / "local_gpu/chi_tiet_cau.jsonl")):
        if r["bo"] == "chinh" and r["pp"] in ("A", "B"):
            for m in ("dieu", "khoan"):
                S.setdefault((r["pp"], m), {})[r["qid"]] = r[f"{m}_toan_phan"]
    dong = []
    for m in ("dieu", "khoan"):
        for a, b in (("A", "A gắn nhãn"), ("A", "B bỏ nhãn"), ("A gắn nhãn", "B"), ("B bỏ nhãn", "B"), ("A", "B")):
            x, y = ([S[p, m][q["qid"]] for q in Q] for p in (a, b))
            h, lo, hi = cb.bootstrap_hieu(x, y, nhom=[loai[q["qid"]] for q in Q])
            dong.append({"muc": m, "tu": a, "sang": b, "tu_diem": round(sum(x) / len(x), 4),
                         "sang_diem": round(sum(y) / len(y), 4), "hieu": round(h, 4), "ci_duoi": round(lo, 4),
                         "ci_tren": round(hi, 4), "mcnemar_p": round(cb.mcnemar(x, y), 4)})
    _ghi("phan_bien_nhan.csv", dong)


def do_nhay() -> None:
    from eval import cham as cb
    from eval.chay_truy_hoi import _td_cho
    from rag import truy_hoi
    vb, sh, dv, cap = _chuan()
    Q = _cau_hoi()
    V = [truy_hoi.nhung_cau_hoi(q["question"]) for q in Q]
    TD = [_td_cho(q["gold"], vb, sh, dv, cap, bool(q["phien_ban"])) for q in Q]
    ten = ["A_s0", "A_s1", "A_s2", "A_s3", "C_s0", "D_s0", "B_s0"]
    S = {}
    for i in ten:
        K = [[c for c, _ in truy_hoi.tim(i, v, k=ch.K_UNG_VIEN)] for v in V]
        for t in (0.3, 0.5, 0.9, 1.0):
            S[i, t] = [cb.recall_k(q["gold"], k, 5, t, td) for q, k, td in zip(Q, K, TD)]
    dong = []
    for tap in ("tất cả", "gold trung lập"):
        co = [j for j, q in enumerate(Q) if tap == "tất cả" or q["trung_lap"]]
        for t in (0.3, 0.5, 0.9, 1.0):
            b = [S["B_s0", t][j] for j in co]
            for i in ten + ["A trung bình 4 điểm bắt đầu"]:
                x = ([sum(S[f"A_s{s}", t][j] for s in range(4)) / 4 for j in co] if i.startswith("A trung")
                     else [S[i, t][j] for j in co])
                h, lo, hi = cb.bootstrap_hieu(x, b, nhom=[Q[j]["loai"] for j in co])
                dong.append({"tap": tap, "tau": t, "chi_muc": i, "R@5": round(sum(x) / len(x), 4),
                             "B_tru": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)})
    _ghi("phan_bien_do_nhay.csv", dong)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("sinh", "cham", "do_nhay"))
    {"sinh": sinh, "cham": cham, "do_nhay": do_nhay}[ap.parse_args().buoc]()
