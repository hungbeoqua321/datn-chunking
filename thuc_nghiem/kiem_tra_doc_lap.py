"""Đo lại B và cấu hình được chọn ở quét tổng trên BỘ KIỂM TRA ĐỘC LẬP (eval/kiem_tra_doc_lap/questions.jsonl).

Cấu hình KS·P1N được chọn trên 110 câu chính + 21 câu đơn vị dài. Bộ kiểm tra gồm câu mới, gold không chồng lên đoạn
nào của hai bộ đó (eval/bo_kiem_tra.py), nên cho biết lợi thế có còn trên câu chưa từng dùng để chọn hay không.
Truy hồi, sinh và chấm dùng đúng hàm của thuc_nghiem/quet_tong.py và thuc_nghiem/sinh_tong.py.

    export CHUNKS_DIR=/e/tach_thu_nghiem/chunks INDEX_DIR=/e/tach_thu_nghiem/index   # chỉ mục của quet_tong
    python -m thuc_nghiem.kiem_tra_doc_lap truy_hoi     # → thuc_nghiem/ket_qua/kiem_tra_truy_hoi.csv
    python -m thuc_nghiem.kiem_tra_doc_lap sinh         # llama-server đang chạy; ghi tiếp được
    python -m thuc_nghiem.kiem_tra_doc_lap cham         # → thuc_nghiem/ket_qua/kiem_tra_sinh.csv
"""
import argparse
import csv
import json

import numpy as np

import cau_hinh as ch
from chunking.base import nap_van_ban
from thuc_nghiem import sinh_tong as st

CAU_HOI = ch.GOC / "eval/kiem_tra_doc_lap/questions.jsonl"
TRUY_HOI = {"B": "T350W", "KS": "KS"}
BIEN = ["B·goc", "KS·P1", "KS·P1N", "KS·N"]
RA = st.RA
st.TRA_LOI = RA / "kiem_tra_sinh.jsonl"


def _cau_hoi() -> list[dict]:
    return [json.loads(x) | {"bo": "kiem_tra"} for x in CAU_HOI.read_text(encoding="utf-8").splitlines() if x.strip()]


st._cau_hoi = _cau_hoi


def _chuan():
    from eval import cham, don_vi
    docs = nap_van_ban()
    cap = cham.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    return {d.doc_id: d.text for d in docs}, {d.doc_id: d.so_hieu for d in docs}, dv, cap


def _bo_loc(ds: list[dict]) -> dict:
    bo = {f"{len(ds)} câu": lambda r: True}
    for n in sorted({x["loai"] for x in ds}):
        bo[f"nhóm {n}"] = lambda r, n=n: r["loai"] == n
    return bo


def truy_hoi() -> None:
    from eval import cham
    from eval.chay_truy_hoi import _do, _td_cho
    from rag import truy_hoi as th
    van_ban, so_hieu, dv, cap = _chuan()
    ds = _cau_hoi()
    tdv = [_td_cho(x["gold"], van_ban, so_hieu, dv, cap, bool(x.get("phien_ban"))) for x in ds]
    vec = [th.nhung_cau_hoi(x["question"]) for x in ds]
    do = ("R@1", "R@5", "R@600t", "MRR")
    diem = {}
    for ten, idx in TRUY_HOI.items():
        kq = [[c for c, _ in th.tim(f"{idx}_s0", vec[i], k=ch.K_UNG_VIEN)] for i in range(len(ds))]
        diem[ten] = [_do(x["gold"], kq[i], tdv[i]) for i, x in enumerate(ds)]
        th._CACHE.clear()
    dong = []
    for t, f in _bo_loc(ds).items():
        i = [k for k, x in enumerate(ds) if f(x)]
        nh = [ds[k]["loai"] for k in i]
        for d in do:
            a = [diem["B"][k][d] for k in i]
            b = [diem["KS"][k][d] for k in i]
            h, lo, hi = cham.bootstrap_hieu(a, b, nhom=nh)
            dong.append({"bo": t, "n": len(i), "do_do": d, "B": round(float(np.mean(a)), 4),
                         "KS": round(float(np.mean(b)), 4), "hieu": round(h, 4), "ci_duoi": round(lo, 4),
                         "ci_tren": round(hi, 4)})
            if d in ("R@5", "MRR"):
                print(dong[-1])
    with open(RA / "kiem_tra_truy_hoi.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(dong[0]))
        w.writeheader()
        w.writerows(dong)


def cham() -> None:
    from eval import cham as cb, cham_trich_dan as ct, ket_qua
    from eval.chay_truy_hoi import _td_cho
    van_ban, so_hieu, dv, cap = _chuan()
    rows = sorted(st._da_co().values(), key=lambda r: r["qid"])
    ct.nap_so_hieu_chunk(sorted({st._y(b)[0] for b in BIEN}))
    for r in rows:
        tdv = _td_cho(r["gold"], van_ban, so_hieu, dv, cap, r["phien_ban"])
        m = ct.cham_mot(r, "dieu", tdv)
        r["dung"], r["du"], r["hm"], r["bia"] = m["toan_phan"], m["du_gold"], ket_qua.phan_loai(r), st._dieu_bia(r)
    dong = []
    for t, f in _bo_loc(_cau_hoi()).items():
        goc = {r["qid"]: r for r in rows if f(r) and r["bien"] == "B·goc"}
        for b in BIEN:
            x = [r for r in rows if f(r) and r["bien"] == b]
            if not x:
                continue
            hm = [r["hm"] for r in x]
            d = {"bien": b, "bo": t, "n": len(x), "dat": hm.count("dat"), "tu_choi": hm.count("tu_choi"),
                 "cat_tran": hm.count("cat_tran"), "trich_dan_dung": round(float(np.mean([r["dung"] for r in x])), 4),
                 "du_gold": round(float(np.mean([r["du"] for r in x])), 4),
                 "dieu_bia": f"{sum(r['bia'][0] for r in x)}/{sum(r['bia'][1] for r in x)}"}
            if b != "B·goc" and len(goc) == len(x):
                h, lo, hi = cb.bootstrap_hieu([goc[r["qid"]]["dung"] for r in x], [r["dung"] for r in x],
                                              nhom=[r["loai"] for r in x])
                d |= {"hieu_vs_B": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)}
            dong.append(d)
            print(d)
    with open(RA / "kiem_tra_sinh.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, ["bien", "bo", "n", "dat", "tu_choi", "cat_tran", "trich_dan_dung", "du_gold",
                                "dieu_bia", "hieu_vs_B", "ci_duoi", "ci_tren"])
        w.writeheader()
        w.writerows(dong)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("truy_hoi", "sinh", "cham"))
    b = ap.parse_args().buoc
    {"truy_hoi": truy_hoi, "sinh": lambda: st.chay_sinh(BIEN), "cham": cham}[b]()
