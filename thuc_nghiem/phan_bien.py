"""Các phép kiểm để trả lời phản biện (báo cáo mục 4.2, 4.3). Không thêm phương pháp mới: chỉ dựng thêm bản gắn nhãn của C, D.

    python -m thuc_nghiem.phan_bien chuan_bi  # dựng + nhúng C_H_s0, D_H_s0 (gắn nhãn như A_H)
    python -m thuc_nghiem.phan_bien sinh      # 660 lượt sinh, cần llama-server (tools/chay-llm-gpu.sh)
    python -m thuc_nghiem.phan_bien cham      # → ket_qua/phan_bien_nhan.csv
    python -m thuc_nghiem.phan_bien do_nhay   # → ket_qua/phan_bien_do_nhay.csv
    python -m thuc_nghiem.phan_bien sinh_170  # 680 lượt sinh trên bộ kiểm tra độc lập
    python -m thuc_nghiem.phan_bien cham_170  # → ket_qua/phan_bien_170.csv

`sinh`/`cham` — tách ranh giới khỏi nhãn ở tầng trích dẫn: A gắn nhãn (A_H_s0) và B bỏ nhãn (Btru_s0) so với A, B;
C, D trần và C, D gắn nhãn so với B.
`do_nhay` — Recall@5 khi đổi ngưỡng phủ τ và khi dời điểm bắt đầu cửa sổ của A (A_s1..A_s3).
"""
import argparse
import csv
import json

import cau_hinh as ch
from thuc_nghiem import sinh_tong as st

RA = ch.GOC / "thuc_nghiem" / "ket_qua"
TRA_LOI = RA / "phan_bien_nhan.jsonl"
BIEN = {"AH·goc": "A gắn nhãn", "BT·goc": "B bỏ nhãn", "C·goc": "C", "CH·goc": "C gắn nhãn",
        "D·goc": "D", "DH·goc": "D gắn nhãn"}


def chuan_bi() -> None:
    """C_H, D_H: ranh giới của C, D + đúng tiền tố mà A_H dùng (Điều chứa từ đầu tiên của chunk)."""
    from chunking import structural as s
    from chunking.base import nap_van_ban
    from rag import chi_muc
    docs = {d.doc_id: d for d in nap_van_ban()}
    khoi = {i: s.phan_tich(d.text) for i, d in docs.items()}

    def nhan(doc_id: str, vt: int) -> str:
        k = next((x for x in khoi[doc_id] if x.start <= vt < x.end), None)
        return s.tien_to_khoi(docs[doc_id], k) if k else s.tien_to_van_ban(docs[doc_id])

    for c in map(json.loads, open(ch.CHUNKS / "A_H_s0.jsonl")):   # kiểm: quy tắc nhãn trùng khít A_H
        if c["n_words"]:
            assert c["tien_to"] == nhan(c["doc_id"], c["start"]), c["chunk_id"]
    for m in ("C", "D"):
        ra = []
        for c in map(json.loads, open(ch.CHUNKS / f"{m}_s0.jsonl")):
            assert not c["tien_to"]
            c["tien_to"] = nhan(c["doc_id"], c["start"])
            c["text"] = c["tien_to"] + "\n" + c["text"]
            c["method"], c["chunk_id"] = f"{m}_H", c["chunk_id"].replace(f"{m}:", f"{m}_H:", 1)
            ra.append(json.dumps(c, ensure_ascii=False))
        (ch.CHUNKS / f"{m}_H_s0.jsonl").write_text("\n".join(ra) + "\n")
        chi_muc.dung(f"{m}_H_s0")


def sinh() -> None:
    st.CHUNK = {"AH": "A_H", "BT": "Btru", "C": "C", "CH": "C_H", "D": "D", "DH": "D_H"}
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


BIEN_170 = {"A·goc": "A", "B+·goc": "B+", "AH·goc": "A gắn nhãn", "DH·goc": "D gắn nhãn"}
TRA_LOI_170 = RA / "phan_bien_170.jsonl"


def sinh_170() -> None:
    """A, B+, A gắn nhãn, D gắn nhãn trên bộ kiểm tra độc lập 170 câu (B lấy từ kiem_tra_sinh.jsonl)."""
    from rag import truy_hoi
    from thuc_nghiem import kiem_tra_doc_lap as kt
    truy_hoi.TEP["B+_s0"] = "B_s0"
    truy_hoi.MO_RONG_DIEU += ("B+_s0",)
    st.CHUNK = {"A": "A", "B+": "B+", "AH": "A_H", "DH": "D_H"}
    st.TRA_LOI, st._cau_hoi = TRA_LOI_170, kt._cau_hoi
    st.chay_sinh(list(BIEN_170))


def cham_170() -> None:
    from eval import cham as cb, cham_trich_dan as ct
    from eval.chay_truy_hoi import _td_cho
    vb, sh, dv, cap = _chuan()
    ct.nap_so_hieu_chunk(["A_s0", "A_H_s0", "B_s0", "D_H_s0"])
    # chỉ mục T350W của quet_tong trùng khít B, chỉ khác tên chunk
    ct._SH_CHUNK.update({k.replace("B:", "T350W:", 1): v for k, v in ct._SH_CHUNK.items() if k.startswith("B:")})
    goc = [r for r in map(json.loads, open(RA / "kiem_tra_sinh.jsonl")) if r["bien"] == "B·goc"]
    S, loai = {}, {r["qid"]: r["loai"] for r in goc}
    for r in goc + [json.loads(x) for x in open(TRA_LOI_170)]:
        td = _td_cho(r["gold"], vb, sh, dv, cap, r["phien_ban"])
        for m in ("dieu", "khoan"):
            S.setdefault((BIEN_170.get(r["bien"], "B"), m), {})[r["qid"]] = ct.cham_mot(r, m, td)["toan_phan"]
    dong = []
    for tap in ["170 câu"] + sorted(set(loai.values())):
        q = sorted(i for i in loai if tap == "170 câu" or loai[i] == tap)
        for m in ("dieu", "khoan"):
            for a in BIEN_170.values():
                x, y = ([S[p, m][i] for i in q] for p in (a, "B"))
                h, lo, hi = cb.bootstrap_hieu(x, y, nhom=[loai[i] for i in q])
                dong.append({"tap": tap, "n": len(q), "muc": m, "tu": a, "sang": "B", "tu_diem": round(sum(x) / len(x), 4),
                             "sang_diem": round(sum(y) / len(y), 4), "hieu": round(h, 4), "ci_duoi": round(lo, 4),
                             "ci_tren": round(hi, 4), "mcnemar_p": round(cb.mcnemar(x, y), 4)})
    _ghi("phan_bien_170.csv", dong)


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
    ct.nap_so_hieu_chunk(["A_s0", "A_H_s0", "Btru_s0", "B_s0", "C_s0", "C_H_s0", "D_s0", "D_H_s0"])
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
        for a, b in (("A", "A gắn nhãn"), ("A", "B bỏ nhãn"), ("A gắn nhãn", "B"), ("B bỏ nhãn", "B"), ("A", "B"),
                     ("C", "B"), ("C gắn nhãn", "B"), ("C", "C gắn nhãn"),
                     ("D", "B"), ("D gắn nhãn", "B"), ("D", "D gắn nhãn")):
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
    ap.add_argument("buoc", choices=("chuan_bi", "sinh", "cham", "do_nhay", "sinh_170", "cham_170"))
    {"chuan_bi": chuan_bi, "sinh": sinh, "cham": cham, "do_nhay": do_nhay,
     "sinh_170": sinh_170, "cham_170": cham_170}[ap.parse_args().buoc]()
