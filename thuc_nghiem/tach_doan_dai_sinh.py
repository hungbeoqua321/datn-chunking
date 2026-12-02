"""Kiểm tầng TRÍCH DẪN cho thử nghiệm tách đơn vị quá dài (thuc_nghiem/tach_doan_dai.py).

Truy hồi chỉ là nửa câu chuyện (đồ án mục 4.6: truy hồi và trích dẫn có thể cho kết luận ngược nhau).
Ở đây sinh câu trả lời cho 21 câu tầng cuối của bộ manh_con với B gốc (W300) và các cấu hình dẫn đầu
ở tầng truy hồi, rồi chấm trích dẫn bằng đúng bộ chấm của đồ án (eval/cham_trich_dan.cham_mot, mức Điều,
khớp hoàn toàn, có bảng cặp tương đương). Prompt, mô hình, ngân sách 1.200 từ: giữ nguyên như B.

    export CHUNKS_DIR=~/tach/chunks INDEX_DIR=~/tach/index    # cùng thư mục với tach_doan_dai.py
    # llama-server đang chạy (tools/chay-llm-gpu.sh)
    python -m thuc_nghiem.tach_doan_dai_sinh sinh      # ghi tiếp được
    python -m thuc_nghiem.tach_doan_dai_sinh cham      # → thuc_nghiem/ket_qua/tach_doan_dai_sinh.csv
"""
import argparse
import csv
import json

import numpy as np

import cau_hinh as ch
from chunking.base import nap_van_ban
from rag import sinh, truy_hoi
from rag.sinh import LoiCat

CAU_HINH = ("W300", "S100", "P10")
RA = ch.GOC / "thuc_nghiem" / "ket_qua"
TRA_LOI = RA / "tach_doan_dai_sinh.jsonl"


def _cau_hoi() -> list[dict]:
    return [x for x in map(json.loads, open(ch.GOC / "eval/manh_con.draft.jsonl")) if x["tap_tang_cuoi"]]


def _da_co() -> dict:
    if not TRA_LOI.exists():
        return {}
    return {(y["qid"], y["cau_hinh"]): y for y in map(json.loads, TRA_LOI.read_text().splitlines())}


def chay_sinh() -> None:
    ds, xong = _cau_hoi(), _da_co()
    cl = sinh.client()
    ra = list(xong.values())
    for x in ds:
        v = truy_hoi.nhung_cau_hoi(x["question"])
        for ten in CAU_HINH:
            if (x["qid"], ten) in xong:
                continue
            idx = f"{ten}_s0"
            kq = truy_hoi.tim(idx, v, k=ch.K_UNG_VIEN)
            khoi = truy_hoi.ngu_canh(idx, kq, ngan_sach=ch.NGAN_SACH_NGU_CANH_TU, k=ch.K_UNG_VIEN)
            try:
                r, cat = sinh.tra_loi(x["question"], khoi, cl, {"qid": x["qid"], "bien_the": f"tach_{ten}",
                                                                "seed": 0}), ""
            except LoiCat as e:
                r, cat = {"tra_loi": ""}, str(e)
            ra.append({"qid": x["qid"], "cau_hinh": ten, "loai": x["loai"], "gold": x["gold"],
                       "question": x["question"], "tra_loi": r["tra_loi"], "cat_tran": bool(cat),
                       "ly_do_cat": cat, "chunk_id": [k["chunk_id"] for k in khoi]})
            TRA_LOI.write_text("\n".join(json.dumps(y, ensure_ascii=False) for y in ra) + "\n")
            print(x["qid"], ten, "CẮT TRẦN" if cat else "", flush=True)


def cham() -> None:
    from eval import cham as cb, cham_trich_dan as ct, ket_qua
    from eval.chay_truy_hoi import _td_cho
    docs = nap_van_ban()
    van_ban = {d.doc_id: d.text for d in docs}
    so_hieu = {d.doc_id: d.so_hieu for d in docs}
    from eval import don_vi
    cap = cb.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    ct.nap_so_hieu_chunk([f"{t}_s0" for t in CAU_HINH])
    rows = sorted(_da_co().values(), key=lambda r: r["qid"])
    diem = {}
    dong = []
    for ten in CAU_HINH:
        ds = [r for r in rows if r["cau_hinh"] == ten]
        d = [ct.cham_mot(r, "dieu", _td_cho(r["gold"], van_ban, so_hieu, dv, cap, False)) for r in ds]
        diem[ten] = [x["toan_phan"] for x in d]
        hm = [ket_qua.phan_loai(r) for r in ds]
        dong.append({"cau_hinh": ten, "n": len(ds), "dat": hm.count("dat"), "tu_choi": hm.count("tu_choi"),
                     "cat_tran": hm.count("cat_tran"), "trich_dan_dung": round(float(np.mean(diem[ten])), 4),
                     "du_gold": round(float(np.mean([x["du_gold"] for x in d])), 4)})
    for x in dong:
        if x["cau_hinh"] != "W300":
            h, lo, hi = cb.bootstrap_hieu(diem["W300"], diem[x["cau_hinh"]])
            x |= {"hieu_vs_W300": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)}
        print(x)
    with open(RA / "tach_doan_dai_sinh.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(dong[-1]))
        w.writeheader()
        w.writerows(dong)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("sinh", "cham"))
    {"sinh": chay_sinh, "cham": cham}[ap.parse_args().buoc]()
