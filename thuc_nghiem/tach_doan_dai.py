"""Thử nghiệm: cách B gặp đơn vị pháp lý QUÁ DÀI thì nên tách tiếp thế nào cho tốt nhất.

B tách Điều → khoản → điểm; đơn vị nào sau ba tầng vẫn > 350 từ ("đơn vị tầng cuối": 107 đơn vị, 3,8% số từ
của kho) thì rơi về cửa sổ cố định 300 từ. Thử nghiệm này CHỈ thay đúng bước đó. Mọi thứ khác của B giữ
nguyên: ngưỡng 350, tiền tố phân cấp, phần đầu văn bản, văn bản không có Điều. Ranh giới không bao giờ ra
ngoài đơn vị đang tách.

Bốn họ cách tách, mỗi họ quét MỘT tham số tăng dần. Đồ án chưa quét họ nào trong số này: B chỉ dùng W300,
E chỉ dùng P95, thử nghiệm độ dài chunk (thuc_nghiem/chay.py) đổi cả ngưỡng 350 lẫn cửa sổ cùng lúc.
  W<n>  cửa sổ cố định n từ                          n = 50, 100, 150, 200, 250, 300   (W300 = B gốc)
  O<o>  cửa sổ 300 từ, chồng lấn o từ                o = 50, 100, 150
  S<n>  gom câu nguyên tới tối đa n từ (cách C)      n = 50, 75, 100, 150, 200, 250, 300
  P<p>  ngữ nghĩa có chặn (bước 3 của E), phân vị p   p = 10, 20, 30, 50, 70, 80, 90, 95   (P95 = Echi_s)

Đánh giá tầng truy hồi (không sinh), bằng đúng hàm của eval/chay_truy_hoi.py:
  - 21 câu manh_con có đáp án trong đơn vị tầng cuối: tập DUY NHẤT nhạy với thay đổi này;
  - 110 câu chính: kiểm tra không làm hỏng chỗ khác.
Hiệu so với W300 kèm bootstrap ghép cặp 95%. Thêm số đo nội tại không cần câu hỏi: số mảnh, % mảnh cắt
ngang câu, mảnh vụn < 50 từ.

Chạy ngoài data/ của đồ án (chỉ mục lớn, không cần giữ):
    export CHUNKS_DIR=~/tach/chunks INDEX_DIR=~/tach/index
    python -m thuc_nghiem.tach_doan_dai nap_san     # chép vector có sẵn của B/E vào bộ đệm → chỉ nhúng phần mới
    python -m thuc_nghiem.tach_doan_dai chunk
    python -m thuc_nghiem.tach_doan_dai nhung
    python -m thuc_nghiem.tach_doan_dai danh_gia    # → thuc_nghiem/ket_qua/tach_doan_dai.{csv,md}
"""
import argparse
import csv
import json
import os
from pathlib import Path

import numpy as np

import cau_hinh as ch
from chunking import base, hybrid, structural
from chunking.base import doc_jsonl, ghi_jsonl, nap_van_ban, so_tu, vi_tri_tu
from chunking.sentence import gom, tach_cau

HO = {"W": (50, 100, 150, 200, 250, 300), "O": (50, 100, 150), "S": (50, 75, 100, 150, 200, 250, 300),
      "P": (10, 20, 30, 50, 70, 80, 90, 95)}
TEN_HO = {"W": "Cửa sổ cố định n từ", "O": "Cửa sổ 300 từ, chồng lấn o từ", "S": "Gom câu nguyên ≤ n từ",
          "P": "Ngữ nghĩa có chặn, phân vị p"}
CAU_HINH = [f"{h}{v}" for h, vs in HO.items() for v in vs]
GOC = "W300"
CS_GOC = base.cua_so
RA = ch.GOC / "thuc_nghiem" / "ket_qua"
if os.environ.get("NHUNG_DIR"):  # bản sao mô hình trên đĩa khác (máy ảo đọc tokenizer.json qua ổ chia sẻ bị lỗi)
    ch.MO_HINH_NHUNG = Path(os.environ["NHUNG_DIR"])


def _kiem_thu_muc() -> None:
    if ch.CHUNKS == ch.DATA / "chunks" or ch.INDEX == ch.DATA / "index":
        raise SystemExit("Đặt CHUNKS_DIR và INDEX_DIR ra ngoài data/ của đồ án.")


_CAU = {"t": None, "c": None}


def _cau(t: str, a: int, b: int) -> list[tuple[int, int]]:
    if _CAU["t"] is not t:  # tách câu một lần cho mỗi văn bản
        _CAU["t"], _CAU["c"] = t, tach_cau(t)
    return [(x, y) for x, y in _CAU["c"] if a <= x and y <= b]


def tach(ten: str, t: str, a: int, b: int) -> list[tuple[int, int, int]]:
    """Tách đơn vị [a, b) theo cấu hình `ten` → [(start, end, số từ)]."""
    h, v = ten[0], int(ten[1:])
    if h == "W":
        return CS_GOC(t, a, b, v)
    if h == "O":
        tu = vi_tri_tu(t, a, b)
        ra, i = [], 0
        while tu:
            lo = tu[i:i + 300]
            ra.append((lo[0][0], lo[-1][1], len(lo)))
            if i + 300 >= len(tu):
                break
            i += 300 - v
        return ra
    cau = _cau(t, a, b)
    if not cau:
        return CS_GOC(t, a, b)
    if h == "S":
        return gom(t, cau, v)
    hybrid.PHAN_VI = v
    V = hybrid._vec_bo_dem(hybrid.cum_cau(t, cau))
    return hybrid.phan_doan_trong_don_vi(t, a, b, V, cau, "duoi")


def chunk_cau_hinh(ten: str, docs) -> list:
    """Chạy đúng structural.chunk của B, chỉ thay hàm cửa sổ ở các đơn vị tầng cuối."""
    ra = []
    for d in docs:
        dv = set(hybrid._don_vi_tang_cuoi(d))

        def cs(text, a, b, *them, _dv=dv):
            if not them and (a, b) in _dv:
                return tach(ten, text, a, b)
            return CS_GOC(text, a, b, *them)

        structural.cua_so = cs
        try:
            cc = structural.chunk(d, 0)
        finally:
            structural.cua_so = CS_GOC
        for c in cc:
            c.method, c.chunk_id = ten, c.chunk_id.replace("B:", f"{ten}:", 1)
        ra += cc
    return ra


def noi_tai(ten: str, docs) -> dict:
    """Số đo không cần câu hỏi, chỉ trên các đơn vị tầng cuối."""
    manh = vun = ngang = mat = so_dv = 0
    tong_tu = []
    for d in docs:
        t = d.text
        for a, b in hybrid._don_vi_tang_cuoi(d):
            ps = tach(ten, t, a, b)
            so_dv += 1
            het_cau = {y for _, y in _cau(t, a, b)}
            phu = np.zeros(b - a, bool)
            for x, y, n in ps:
                manh += 1
                vun += n < 50
                ngang += (y < b) and (y not in het_cau)
                phu[x - a:y - a] = True
                tong_tu.append(n)
            mat += sum(1 for i in np.flatnonzero(~phu) if not t[a + i].isspace())
    return {"mảnh": manh, "TB từ/mảnh": round(float(np.mean(tong_tu)), 1), "mảnh <50 từ": int(vun),
            "% cắt ngang câu": round(100 * ngang / max(1, manh - so_dv), 1), "ký tự mất": int(mat)}


def nap_san() -> None:
    """Chép vector đã nhúng của B và các biến thể E vào bộ đệm: chunk không đổi khỏi phải nhúng lại."""
    from rag import chi_muc
    _kiem_thu_muc()
    ch.INDEX.mkdir(parents=True, exist_ok=True)
    co = chi_muc._nap_cache()
    them = 0
    with open(chi_muc.CACHE, "ab") as fv, open(chi_muc.KEYS, "a") as fk:
        for ten in ("B_s0", "Echi_s_s0", "Eduoi_s0"):
            d = ch.DATA / "index" / ten
            m = np.fromfile(d / "emb.f32", dtype=np.float32).reshape(-1, chi_muc.DIM)
            for i, x in enumerate(open(d / "chunks.jsonl")):
                k = chi_muc.sha(json.loads(x)["text"])
                if k not in co:
                    co[k] = len(co)
                    fv.write(m[i].tobytes())
                    fk.write(k + "\n")
                    them += 1
    print(f"bộ đệm: thêm {them} vector, tổng {len(co)}")


def kiem_mo_hinh(n: int = 20) -> float:
    """Nhúng lại n chunk của B, so với vector đã lưu → cos nhỏ nhất (phải ≈ 1)."""
    from rag import nhung
    d = ch.DATA / "index" / "B_s0"
    m = np.fromfile(d / "emb.f32", dtype=np.float32).reshape(-1, 768)
    cs = [json.loads(x)["text"] for _, x in zip(range(n), open(d / "chunks.jsonl"))]
    v = nhung.nhung(cs)
    return float(np.min(np.sum(v * m[:n], axis=1)))


def dung_chunk() -> None:
    _kiem_thu_muc()
    docs = nap_van_ban()
    print(f"kiểm mô hình nhúng: cos nhỏ nhất so với vector đã lưu = {kiem_mo_hinh():.5f}", flush=True)
    hybrid.chuan_bi(docs)  # vector cụm 3 câu cho họ P (chỉ của đơn vị tầng cuối)
    goc = [(c.start, c.end, c.text) for c in doc_jsonl(ch.DATA / "chunks" / "B_s0.jsonl")]
    nt = {}
    for ten in CAU_HINH:
        ds = chunk_cau_hinh(ten, docs)
        if ten == GOC:
            assert [(c.start, c.end, c.text) for c in ds] == goc, "W300 phải trùng khít B gốc"
            print("W300 trùng khít B gốc:", len(ds), "chunk")
        ghi_jsonl(ch.CHUNKS / f"{ten}_s0.jsonl", ds)
        nt[ten] = noi_tai(ten, docs) | {"chunk": len(ds)}
        print(ten, nt[ten], flush=True)
    (ch.CHUNKS / "noi_tai.json").write_text(json.dumps(nt, ensure_ascii=False, indent=1))


def nhung_tat_ca() -> None:
    from rag import chi_muc
    _kiem_thu_muc()
    for ten in CAU_HINH:
        chi_muc.dung(f"{ten}_s0")


def danh_gia() -> None:
    from eval import cham, don_vi
    from eval.chay_truy_hoi import _do, _td_cho
    from rag import truy_hoi
    _kiem_thu_muc()
    docs = nap_van_ban()
    van_ban = {d.doc_id: d.text for d in docs}
    so_hieu = {d.doc_id: d.so_hieu for d in docs}
    cap = cham.doc_cap()
    dv = {}
    for d in docs:
        if d.so_hieu in cap:
            ci = don_vi.chi_muc(d)
            dv[d.doc_id] = ci["dieu"] + ci["khoan"] + ci["diem"] + ci["doan"]
    bo = {
        "tầng cuối (21 câu)": [x for x in map(json.loads, open(ch.GOC / "eval/manh_con.draft.jsonl"))
                               if x["tap_tang_cuoi"]],
        "bộ chính (110 câu)": [json.loads(x) for x in open(ch.GOC / "eval/questions.jsonl") if x.strip()],
    }
    chuan = {t: ([_td_cho(x["gold"], van_ban, so_hieu, dv, cap, bool(x.get("phien_ban"))) for x in ds],
                 [truy_hoi.nhung_cau_hoi(x["question"]) for x in ds]) for t, ds in bo.items()}
    do = ("R@1", "R@3", "R@5", "R@600t", "MRR")
    diem = {}
    for ten in CAU_HINH:
        for t, ds in bo.items():
            td, vec = chuan[t]
            kq = [[c for c, _ in truy_hoi.tim(f"{ten}_s0", vec[i], k=ch.K_UNG_VIEN)] for i in range(len(ds))]
            diem[(ten, t)] = {d: [_do(x["gold"], kq[i], td[i])[d] for i, x in enumerate(ds)] for d in do}
        truy_hoi._CACHE.clear()
        print(ten, {t: round(float(np.mean(diem[(ten, t)]["R@5"])), 3) for t in bo}, flush=True)
    nt = json.loads((ch.CHUNKS / "noi_tai.json").read_text())
    dong = []
    for ten in CAU_HINH:
        for t, ds in bo.items():
            nh = [x.get("loai", "") for x in ds]
            for d in do:
                a, b = diem[(GOC, t)][d], diem[(ten, t)][d]
                h, lo, hi = cham.bootstrap_hieu(a, b, nhom=nh) if ten != GOC else (0, 0, 0)
                dong.append({"cau_hinh": ten, "bo": t, "do_do": d, "gia_tri": round(float(np.mean(b)), 4),
                             "hieu_vs_W300": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)})
    RA.mkdir(parents=True, exist_ok=True)
    with open(RA / "tach_doan_dai.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    (RA / "tach_doan_dai.json").write_text(json.dumps({"noi_tai": nt}, ensure_ascii=False, indent=1))
    print("→", RA / "tach_doan_dai.csv")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("nap_san", "chunk", "nhung", "danh_gia"))
    a = ap.parse_args()
    {"nap_san": nap_san, "chunk": dung_chunk, "nhung": nhung_tat_ca, "danh_gia": danh_gia}[a.buoc]()
