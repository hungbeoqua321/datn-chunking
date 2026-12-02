"""Kiểm tầng TRÍCH DẪN cho quét tổng (thuc_nghiem/quet_tong.py) và cho lỗi bịa số Điều.

Mỗi biến = (bộ chunk, lời nhắc, nhãn nguồn). Sinh cho 110 câu chính + 21 câu đơn vị dài, chấm bằng đúng bộ
chấm của đồ án (eval/cham_trich_dan.cham_mot, mức Điều, khớp hoàn toàn, có bảng cặp tương đương).
Mô hình, ngân sách 1.200 từ, 50 ứng viên, 384 token, nhiệt độ 0: giữ nguyên như bảng chính.

Lời nhắc:  goc = rag.sinh.HE_THONG;  P1 = gốc + quy tắc "không tự đặt số Điều" (eval/thu_them.py, đã có).
Nhãn nguồn (N): chunk của văn bản KHÔNG chia Điều được đưa cho mô hình kèm dòng
    "(Văn bản này không chia Điều; căn cứ chỉ ghi số hiệu.)"
ngay trên thân — chỉ ở tầng sinh, không đổi chuỗi nhúng nên truy hồi không đổi. Lý do: ở nhóm khong_co_dieu,
B truy hồi trúng 14/15 câu nhưng 0/15 câu trích dẫn đúng — mô hình tự đặt số Điều, 8/15 lần đúng chuỗi
"Điều 5 khoản 2" của ví dụ trong lời nhắc.

    export CHUNKS_DIR=~/tach/chunks INDEX_DIR=~/tach/index    # llama-server đang chạy (tools/chay-llm-gpu.sh)
    python -m thuc_nghiem.sinh_tong sinh B·goc B·P1 ...        # ghi tiếp được
    python -m thuc_nghiem.sinh_tong cham                       # → thuc_nghiem/ket_qua/sinh_tong.csv
"""
import argparse
import csv
import json

import numpy as np

import cau_hinh as ch
from chunking.base import nap_van_ban
from eval.thu_them import LOI_NHAC
from rag import sinh, truy_hoi
from rag.sinh import LoiCat

NHAN_KHONG_DIEU = "(Văn bản này không chia Điều; căn cứ chỉ ghi số hiệu.)"
CHUNK = {"B": "T350W", "P10": "T350P", "T300P": "T300P", "T400P": "T400P", "T500P": "T500P", "KS": "KS", "KP": "KP",
         "X400": "X400", "X450": "X450", "X500": "X500"}
RA = ch.GOC / "thuc_nghiem" / "ket_qua"
TRA_LOI = RA / "sinh_tong.jsonl"


def _y(bien: str) -> tuple[str, str, bool]:
    """'P10·P1N' → (chỉ mục 'T350P_s0', lời nhắc 'P1', nhãn nguồn True)."""
    c, p = bien.split("·")
    nhan = p.endswith("N")
    return f"{CHUNK[c]}_s0", (p[:-1] if nhan else p) or "goc", nhan


def _cau_hoi() -> list[dict]:
    chinh = [json.loads(x) | {"bo": "chinh"} for x in open(ch.GOC / "eval/questions.jsonl") if x.strip()]
    dai = [x | {"bo": "dai"} for x in map(json.loads, open(ch.GOC / "eval/manh_con.draft.jsonl")) if x["tap_tang_cuoi"]]
    return chinh + dai


def _da_co() -> dict:
    if not TRA_LOI.exists():
        return {}
    return {(y["qid"], y["bien"]): y for y in map(json.loads, TRA_LOI.read_text().splitlines())}


def chay_sinh(bien: list[str]) -> None:
    ds, xong = _cau_hoi(), _da_co()
    cl = sinh.client()
    ra = list(xong.values())
    for b in bien:
        idx, ln, nhan = _y(b)
        for x in ds:
            if (x["qid"], b) in xong:
                continue
            v = truy_hoi.nhung_cau_hoi(x["question"])
            kq = truy_hoi.tim(idx, v, k=ch.K_UNG_VIEN)
            khoi = truy_hoi.ngu_canh(idx, kq, ngan_sach=ch.NGAN_SACH_NGU_CANH_TU, k=ch.K_UNG_VIEN)
            if nhan:
                fb = {c["chunk_id"] for c, _ in kq if c.get("fallback")}
                khoi = [k | {"text": NHAN_KHONG_DIEU + "\n" + k["text"]} if k["chunk_id"] in fb else k for k in khoi]
            try:
                r, cat = sinh.tra_loi(x["question"], khoi, cl, {"qid": x["qid"], "bien_the": f"tong_{b}", "seed": 0},
                                      he_thong=LOI_NHAC[ln]), ""
            except LoiCat as e:
                r, cat = {"tra_loi": ""}, str(e)
            ra.append({"qid": x["qid"], "bo": x["bo"], "bien": b, "loai": x["loai"], "gold": x["gold"],
                       "phien_ban": bool(x.get("phien_ban")), "question": x["question"], "tra_loi": r["tra_loi"],
                       "cat_tran": bool(cat), "ly_do_cat": cat, "chunk_id": [k["chunk_id"] for k in khoi],
                       "so_hieu_ngu_canh": [k["so_hieu"] for k in khoi], "ngu_canh": "\n".join(k["text"] for k in khoi)})
            TRA_LOI.write_text("\n".join(json.dumps(y, ensure_ascii=False) for y in ra) + "\n")
            print(x["qid"], b, "CẮT TRẦN" if cat else "", flush=True)
        truy_hoi._CACHE.clear()


def _dieu_bia(r: dict) -> tuple[int, int]:
    """(số Điều được trích mà chuỗi 'Điều N' không có trong ngữ cảnh, số Điều được trích)."""
    from eval import trich_dan
    dieu = {t[1] for t in trich_dan.boc(r["tra_loi"] or "") if t[1] is not None}   # (số hiệu, Điều, khoản, điểm)
    bia = sum(f"Điều {d}" not in r["ngu_canh"] for d in dieu)
    return bia, len(dieu)


def cham() -> None:
    from eval import cham as cb, cham_trich_dan as ct, don_vi, ket_qua
    from eval.chay_truy_hoi import _td_cho
    docs = nap_van_ban()
    van_ban = {d.doc_id: d.text for d in docs}
    so_hieu = {d.doc_id: d.so_hieu for d in docs}
    cap = cb.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    rows = sorted(_da_co().values(), key=lambda r: r["qid"])
    bien = list(dict.fromkeys(r["bien"] for r in rows))
    ct.nap_so_hieu_chunk(sorted({_y(b)[0] for b in bien}))
    for r in rows:
        tdv = _td_cho(r["gold"], van_ban, so_hieu, dv, cap, r["phien_ban"])
        r["dung"] = ct.cham_mot(r, "dieu", tdv)["toan_phan"]
        r["du"] = ct.cham_mot(r, "dieu", tdv)["du_gold"]
        r["hm"] = ket_qua.phan_loai(r)
        r["bia"] = _dieu_bia(r)
    bo_loc = {"110 câu": lambda r: r["bo"] == "chinh", "21 câu đơn vị dài": lambda r: r["bo"] == "dai"}
    for nhom in sorted({r["loai"] for r in rows if r["bo"] == "chinh"}):
        bo_loc[f"nhóm {nhom}"] = lambda r, n=nhom: r["bo"] == "chinh" and r["loai"] == n
    dong = []
    for t, f in bo_loc.items():
        goc = {r["qid"]: r for r in rows if f(r) and r["bien"] == "B·goc"}
        for b in bien:
            x = [r for r in rows if f(r) and r["bien"] == b]
            if not x:
                continue
            hm = [r["hm"] for r in x]
            d = {"bien": b, "bo": t, "n": len(x), "dat": hm.count("dat"), "tu_choi": hm.count("tu_choi"),
                 "cat_tran": hm.count("cat_tran"), "trich_dan_dung": round(float(np.mean([r["dung"] for r in x])), 4),
                 "du_gold": round(float(np.mean([r["du"] for r in x])), 4),
                 "dieu_bia": f"{sum(r['bia'][0] for r in x)}/{sum(r['bia'][1] for r in x)}"}
            if b != "B·goc" and len(goc) == len(x):
                a = [goc[r["qid"]]["dung"] for r in x]
                h, lo, hi = cb.bootstrap_hieu(a, [r["dung"] for r in x],
                                              nhom=[r["loai"] for r in x] if t == "110 câu" else None)
                d |= {"hieu_vs_B": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)}
            dong.append(d)
            print(d)
    with open(RA / "sinh_tong.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["bien", "bo", "n", "dat", "tu_choi", "cat_tran", "trich_dan_dung", "du_gold",
                                "dieu_bia", "hieu_vs_B", "ci_duoi", "ci_tren"])
        w.writeheader()
        w.writerows(dong)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("sinh", "cham"))
    ap.add_argument("bien", nargs="*")
    a = ap.parse_args()
    chay_sinh(a.bien) if a.buoc == "sinh" else cham()
