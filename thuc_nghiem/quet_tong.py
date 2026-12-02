"""Quét tổng: nhích các tham số CÒN LẠI của B (sau thử nghiệm tach_doan_dai) để tìm cấu hình tốt nhất.

Thử nghiệm trước chỉ đổi cách tách đơn vị tầng cuối, giữ ngưỡng 350 từ. Ở đây đổi thêm hai thứ, mỗi lần
một trục, mọi thứ khác giữ như B:

  T<N><x>  ngưỡng tách tiếp (DIEU_TOI_DA) N = 200, 250, 300, 350, 400, 500, 700 từ;
           đơn vị vẫn > N sau Điều/khoản/điểm thì tách bằng x = W (cửa sổ 300, như B) hoặc P (P10).
           T350W = B gốc (kiểm trùng khít), T350P = P10 của tach_doan_dai.
           Khác thuc_nghiem/chay.py: ở đó B<N> đổi ngưỡng VÀ cỡ cửa sổ cùng lúc nên không tách được tác động.
  K<x>     ngưỡng 350 + P10, và văn bản KHÔNG có Điều (B đang cắt cửa sổ 300 từ) thì tách bằng
           x = P (ngữ nghĩa P10) hoặc S (gom câu ≤ 100 từ).
  X<N>     ghép: ngưỡng N = 400, 450, 500 + P10 + văn bản không Điều gom câu ≤ 100 từ.

Đánh giá truy hồi bằng đúng hàm của eval/chay_truy_hoi.py, trên 110 câu chính (có cột riêng cho từng nhóm)
và 21 câu đơn vị dài. Hiệu so với B (T350W), bootstrap ghép cặp 95%.

    export CHUNKS_DIR=~/tach/chunks INDEX_DIR=~/tach/index     # cùng bộ đệm với tach_doan_dai
    python -m thuc_nghiem.quet_tong chunk
    python -m thuc_nghiem.quet_tong nhung
    python -m thuc_nghiem.quet_tong danh_gia        # → thuc_nghiem/ket_qua/quet_tong.csv
"""
import argparse
import csv
import json

import numpy as np

import cau_hinh as ch
from chunking import hybrid, structural
from chunking.base import ghi_jsonl, nap_van_ban
from chunking.semantic import cum_cau
from chunking.sentence import gom, tach_cau
from thuc_nghiem import tach_doan_dai as td

NGUONG = (200, 250, 300, 350, 400, 500, 700)
KET_HOP = (400, 450, 500)   # X<N> = T<N>P + KS: ghép hai thay đổi có lợi ở hai trục trên
CAU_HINH = [f"T{n}{x}" for n in NGUONG for x in "WP"] + ["KP", "KS"] + [f"X{n}" for n in KET_HOP]
GOC = "T350W"
RA = ch.GOC / "thuc_nghiem" / "ket_qua"


def _y(ten: str) -> tuple[int, str, str | None]:
    """(ngưỡng, cách tách đơn vị dài, cách tách văn bản không Điều | None = cửa sổ như B)."""
    if ten.startswith("K"):
        return 350, "P10", "P10" if ten == "KP" else "S100"
    if ten.startswith("X"):
        return int(ten[1:]), "P10", "S100"
    return int(ten[1:-1]), "W300" if ten[-1] == "W" else "P10", None


def _khong_dieu(d) -> bool:
    return bool(d.text.strip()) and not structural.phan_tich(d.text)


def chuan_bi(docs) -> None:
    """Nhúng cụm 3 câu cho mọi đơn vị có thể phải tách ngữ nghĩa ở MỌI ngưỡng + văn bản không có Điều."""
    from rag import chi_muc
    cum = set()
    cu = ch.DIEU_TOI_DA
    try:
        for n in sorted(set(NGUONG) | set(KET_HOP)):
            ch.DIEU_TOI_DA = n
            for d in docs:
                cau = tach_cau(d.text)
                for a, b in hybrid._don_vi_tang_cuoi(d):
                    c = [(x, y) for x, y in cau if a <= x and y <= b]
                    if c:
                        cum.update(cum_cau(d.text, c))
    finally:
        ch.DIEU_TOI_DA = cu
    for d in docs:
        if _khong_dieu(d):
            c = tach_cau(d.text)
            if c:
                cum.update(cum_cau(d.text, c))
    cum = sorted(cum)
    print(f"{len(cum)} cụm 3 câu cần vector", flush=True)
    idx = chi_muc.nhung_bo_dem(cum)
    bo = np.memmap(chi_muc.CACHE, dtype=np.float32, mode="r").reshape(-1, chi_muc.DIM)
    hybrid._BANG = (bo, idx)


def _tach_toan_van(cach: str, t: str) -> list[tuple[int, int, int]]:
    cau = tach_cau(t)
    if not cau:
        return td.CS_GOC(t, 0, len(t))
    if cach == "S100":
        return gom(t, cau, 100)
    hybrid.PHAN_VI = 10
    V = hybrid._vec_bo_dem(hybrid.cum_cau(t, cau))
    return hybrid.phan_doan_trong_don_vi(t, 0, len(t), V, cau, "duoi")


def chunk_cau_hinh(ten: str, docs) -> list:
    nguong, dai, kd = _y(ten)
    cu = ch.DIEU_TOI_DA
    ch.DIEU_TOI_DA = nguong
    ra = []
    try:
        for d in docs:
            dv = set(hybrid._don_vi_tang_cuoi(d))
            toan = kd is not None and _khong_dieu(d)

            def cs(text, a, b, *them, _dv=dv, _toan=toan):
                if _toan and (a, b) == (0, len(text)):
                    return _tach_toan_van(kd, text)
                if not them and (a, b) in _dv:
                    return td.tach(dai, text, a, b)
                return td.CS_GOC(text, a, b, *them)

            structural.cua_so = cs
            try:
                cc = structural.chunk(d, 0)
            finally:
                structural.cua_so = td.CS_GOC
            for c in cc:
                c.method, c.chunk_id = ten, c.chunk_id.replace("B:", f"{ten}:", 1)
            ra += cc
    finally:
        ch.DIEU_TOI_DA = cu
    return ra


def dung_chunk() -> None:
    td._kiem_thu_muc()
    docs = nap_van_ban()
    chuan_bi(docs)
    goc = [(c.start, c.end, c.text) for c in td.doc_jsonl(ch.DATA / "chunks" / "B_s0.jsonl")]
    p10 = [(c.start, c.end, c.text) for c in td.doc_jsonl(ch.CHUNKS / "P10_s0.jsonl")]
    nt = {}
    for ten in CAU_HINH:
        ds = chunk_cau_hinh(ten, docs)
        mau = [(c.start, c.end, c.text) for c in ds]
        if ten == GOC:
            assert mau == goc, "T350W phải trùng khít B gốc"
        if ten == "T350P":
            assert mau == p10, "T350P phải trùng khít P10 của tach_doan_dai"
        ghi_jsonl(ch.CHUNKS / f"{ten}_s0.jsonl", ds)
        n = [c.n_words for c in ds]
        nt[ten] = {"chunk": len(ds), "TB từ": round(float(np.mean(n)), 1), "mảnh <50 từ": int(sum(x < 50 for x in n)),
                   "mảnh >350 từ": int(sum(x > 350 for x in n))}
        print(ten, nt[ten], flush=True)
    (RA / "quet_tong_noi_tai.json").write_text(json.dumps(nt, ensure_ascii=False, indent=1))


def nhung_tat_ca() -> None:
    from rag import chi_muc
    td._kiem_thu_muc()
    for ten in CAU_HINH:
        chi_muc.dung(f"{ten}_s0")


def danh_gia() -> None:
    from eval import cham, don_vi
    from eval.chay_truy_hoi import _do, _td_cho
    from rag import truy_hoi
    td._kiem_thu_muc()
    docs = nap_van_ban()
    van_ban = {d.doc_id: d.text for d in docs}
    so_hieu = {d.doc_id: d.so_hieu for d in docs}
    cap = cham.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    chinh = [json.loads(x) for x in open(ch.GOC / "eval/questions.jsonl") if x.strip()]
    bo = {"110 câu": chinh,
          "21 câu đơn vị dài": [x for x in map(json.loads, open(ch.GOC / "eval/manh_con.draft.jsonl"))
                                if x["tap_tang_cuoi"]]}
    for nhom in sorted({x["loai"] for x in chinh}):
        bo[f"nhóm {nhom}"] = [x for x in chinh if x["loai"] == nhom]
    chuan = {t: ([_td_cho(x["gold"], van_ban, so_hieu, dv, cap, bool(x.get("phien_ban"))) for x in ds],
                 [truy_hoi.nhung_cau_hoi(x["question"]) for x in ds]) for t, ds in bo.items()}
    do = ("R@1", "R@5", "R@600t", "R@1200t", "MRR")
    diem = {}
    for ten in CAU_HINH:
        for t, ds in bo.items():
            tdv, vec = chuan[t]
            kq = [[c for c, _ in truy_hoi.tim(f"{ten}_s0", vec[i], k=ch.K_UNG_VIEN)] for i in range(len(ds))]
            diem[(ten, t)] = {d: [_do(x["gold"], kq[i], tdv[i])[d] for i, x in enumerate(ds)] for d in do}
        truy_hoi._CACHE.clear()
        print(ten, {t: round(float(np.mean(diem[(ten, t)]["MRR"])), 3) for t in list(bo)[:2]}, flush=True)
    dong = []
    for ten in CAU_HINH:
        for t, ds in bo.items():
            nh = [x.get("loai", "") for x in ds]
            for d in do:
                a, b = diem[(GOC, t)][d], diem[(ten, t)][d]
                h, lo, hi = cham.bootstrap_hieu(a, b, nhom=nh) if ten != GOC else (0, 0, 0)
                dong.append({"cau_hinh": ten, "bo": t, "n": len(ds), "do_do": d,
                             "gia_tri": round(float(np.mean(b)), 4), "hieu_vs_B": round(h, 4),
                             "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)})
    with open(RA / "quet_tong.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    print("→", RA / "quet_tong.csv")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("chunk", "nhung", "danh_gia"))
    {"chunk": dung_chunk, "nhung": nhung_tat_ca, "danh_gia": danh_gia}[ap.parse_args().buoc]()
