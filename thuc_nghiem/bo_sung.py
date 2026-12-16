"""Thí nghiệm bổ sung theo góp ý phản biện (báo cáo mục 4.9–4.11). Không thêm phương pháp chia mới.

    python -m thuc_nghiem.bo_sung mau            # hai tệp cho NGƯỜI điền: eval/cau_hoi_nguoi/mau.csv, eval/cham_nguoi/mau.csv
    python -m thuc_nghiem.bo_sung bm25           # truy hồi bằng BM25 [10] thay halong → ket_qua/bo_sung_bm25.csv
    python -m thuc_nghiem.bo_sung sinh_bm25      # sinh B, A gắn nhãn, KS·N trên 170 câu với ngữ cảnh BM25
    python -m crawl.nguon_hf && python -m thuc_nghiem.bo_sung kho_400   # kho 205 + 195 văn bản; rồi danh_gia_400, sinh_400
    python -m thuc_nghiem.bo_sung kho_rong       # thêm văn bản vào kho làm nhiễu, dựng chỉ mục *_R
    python -m thuc_nghiem.bo_sung danh_gia_rong  # truy hồi trên kho rộng → ket_qua/bo_sung_kho_rong.csv
    python -m thuc_nghiem.bo_sung sinh_rong      # sinh B, B+, KS·N trên 170 câu với kho rộng
    python -m thuc_nghiem.bo_sung sinh_8b        # llama-server chạy Qwen3-8B; 85 câu đại diện
    python -m thuc_nghiem.bo_sung sinh_4bkm      # như trên nhưng Qwen3-4B Q4_K_M (cùng kiểu lượng tử hoá với 8B)
    python -m thuc_nghiem.bo_sung tai_bge        # tải BAAI/bge-m3 (2,3 GB) vào models/bge_m3, kiểm sha256
    NHUNG_DEVICE=cuda python -m thuc_nghiem.bo_sung nhung_bge   # nhúng lại đúng các chunk cũ bằng BGE-M3 → ket_qua/bo_sung_bge.csv
    python -m thuc_nghiem.bo_sung sinh_bge       # sinh B, B+, A gắn nhãn, KS·N trên 170 câu với ngữ cảnh BGE-M3
    python -m thuc_nghiem.bo_sung cham           # chấm trích dẫn mọi lượt sinh bổ sung → ket_qua/bo_sung_sinh.csv
    python -m thuc_nghiem.bo_sung hieu_chinh     # Holm cho họ so sánh chính → ket_qua/bo_sung_holm.csv
    python -m thuc_nghiem.bo_sung nguoi_truy_hoi # bộ câu hỏi viết theo tình huống (eval/cau_hoi_nguoi): truy hồi + trùng từ
    python -m thuc_nghiem.bo_sung sinh_nguoi     # sinh B, A gắn nhãn, KS·N trên bộ đó (cần llama-server Q4_0)
    python -m thuc_nghiem.bo_sung noi_dung       # gộp điểm đúng/đủ do Claude chấm + độ khớp với người → bo_sung_noi_dung.csv

Chỉ mục KS nằm ở thư mục của quét tổng: export CHUNKS_DIR=/e/tach_thu_nghiem/chunks INDEX_DIR=/e/tach_thu_nghiem/index
không cần — các hàm dưới tự trỏ đúng thư mục cho từng chỉ mục (bảng NGUON).
"""
import argparse
import csv
import json
import random
import re
from pathlib import Path

import numpy as np

import cau_hinh as ch

RA = ch.GOC / "thuc_nghiem" / "ket_qua"
TACH = Path("E:/tach_thu_nghiem")
RONG = Path("E:/kho_rong")
SEED = 2028


# ─────────────────────────────── tệp mẫu cho người ───────────────────────────────
def _tu(s: str) -> set[str]:
    return set(re.findall(r"\w+", s.lower()))


def mau() -> None:
    """40 đoạn gold mới (không chồng bộ chính, chunk con, bộ 170) + 50 câu trả lời đã trộn, ẩn tên phương pháp."""
    from chunking.base import nap_van_ban
    from eval import bo_kiem_tra as bk
    from eval.don_vi import chi_muc
    rng = random.Random(SEED)
    dung = bk._da_dung()
    for x in map(json.loads, open(ch.GOC / "eval/kiem_tra_doc_lap/questions.jsonl", encoding="utf-8")):
        for g in x["gold"]:
            dung.setdefault(g["doc_id"], []).append((g["start"], g["end"]))
    docs = nap_van_ban()
    # chỉ văn bản còn hiệu lực, không phải bản cũ trong họ phiên bản (tránh gold rơi vào bản đã bị thay)
    ung = {"khoan": [], "doan": []}
    for d in docs:
        if d.meta["vai_trong_ho"] == "goc" or d.meta["hieu_luc"] == "Hết hiệu lực toàn bộ":
            continue
        cm = chi_muc(d)
        for loai in ung:
            for u in cm[loai]:
                n = len(d.text[u.start:u.end].split())
                if 40 <= n <= 220 and not any(a < u.end and u.start < b for a, b in dung.get(d.doc_id, [])):
                    ung[loai].append((d, u))
    chon, dem = [], {}
    for loai, can in (("khoan", 34), ("doan", 6)):
        rng.shuffle(ung[loai])
        for d, u in ung[loai]:
            if dem.get(d.doc_id, 0) >= 2:
                continue
            dem[d.doc_id] = dem.get(d.doc_id, 0) + 1
            chon.append((d, u))
            if sum(1 for _, v in chon if (v.khoan is not None) == (loai == "khoan")) >= can:
                break
    thu = ch.GOC / "eval" / "cau_hoi_nguoi"
    thu.mkdir(exist_ok=True)
    with open(thu / "mau.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "so_hieu", "vi_tri", "doc_id", "start", "end", "nguyen_van", "cau_hoi"])
        for i, (d, u) in enumerate(chon, 1):
            w.writerow([f"h{i:02d}", d.so_hieu, u.nhan(), d.doc_id, u.start, u.end,
                        d.text[u.start:u.end].strip(), ""])
    print(f"{len(chon)} đoạn → {thu / 'mau.csv'}")

    # 50 câu trả lời: bộ 170, 4 phương pháp, lấy phân tầng theo nhóm; trộn, ẩn tên
    tl = [r for r in map(json.loads, open(RA / "kiem_tra_sinh.jsonl", encoding="utf-8")) if r["bien"] == "B·goc"]
    tl += [r for r in map(json.loads, open(RA / "kiem_tra_sinh.jsonl", encoding="utf-8")) if r["bien"] == "KS·N"]
    tl += [r for r in map(json.loads, open(RA / "phan_bien_170.jsonl", encoding="utf-8"))
           if r["bien"] in ("B+·goc", "AH·goc")]
    tl = [r for r in tl if r["tra_loi"]]
    van = {d.doc_id: d.text for d in docs}
    rng.shuffle(tl)
    lay, qid = [], set()
    for r in tl:
        if r["qid"] in qid:
            continue
        qid.add(r["qid"])
        lay.append(r)
        if len(lay) == 50:
            break
    thu = ch.GOC / "eval" / "cham_nguoi"
    thu.mkdir(exist_ok=True)
    with open(thu / "khoa.json", "w", encoding="utf-8") as fh:   # khoá giải mã, người chấm không mở
        json.dump({f"c{i:02d}": [r["qid"], r["bien"]] for i, r in enumerate(lay, 1)}, fh, ensure_ascii=False)
    with open(thu / "mau.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "cau_hoi", "dap_an_goc", "tra_loi", "dung_0_2", "du_0_2", "ghi_chu"])
        for i, r in enumerate(lay, 1):
            g = "\n---\n".join(van[x["doc_id"]][x["start"]:x["end"]].strip() for x in r["gold"])
            w.writerow([f"c{i:02d}", r["question"], g, r["tra_loi"], "", "", ""])
    print(f"{len(lay)} câu trả lời → {thu / 'mau.csv'}")


# ─────────────────────────────── chỉ mục, câu hỏi, độ đo dùng chung ───────────────────────────────
# tên ngắn → (thư mục chỉ mục, tên chỉ mục). KS = B + P10 cho đơn vị dài + gom câu ≤ 100 từ cho văn bản không Điều.
NGUON = {"A": (ch.DATA / "index", "A_s0"), "A gắn nhãn": (ch.DATA / "index", "A_H_s0"),
         "B": (ch.DATA / "index", "B_s0"), "C": (ch.DATA / "index", "C_s0"), "D": (ch.DATA / "index", "D_s0"),
         "KS": (TACH / "index", "KS_s0")}


def _nap(thu: Path, ten: str):
    from rag import chi_muc
    cu = ch.INDEX
    ch.INDEX = thu
    try:
        return chi_muc.nap(ten)
    finally:
        ch.INDEX = cu


def _bo_cau_hoi() -> dict[str, list[dict]]:
    from thuc_nghiem import kiem_tra_doc_lap as kt
    chinh = [json.loads(x) for x in open(ch.GOC / "eval/questions.jsonl", encoding="utf-8") if x.strip()]
    return {"110 câu": chinh, "170 câu": kt._cau_hoi()}


def _chuan():
    from thuc_nghiem import kiem_tra_doc_lap as kt
    return kt._chuan()


def _ghi(ten: str, dong: list[dict]) -> None:
    with open(RA / ten, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(dict.fromkeys(k for d in dong for k in d)))
        w.writeheader()
        w.writerows(dong)
    for d in dong:
        print(d)


def _bang_truy_hoi(kq: dict[tuple[str, str], list[list[dict]]], ten_tep: str, goc="B", bo=None) -> None:
    """kq[(bộ, phương pháp)] = danh sách top-50 chunk từng câu → bảng R@5, R@600t, MRR theo bộ và nhóm, hiệu so với `goc`."""
    from eval import cham
    from eval.chay_truy_hoi import _do, _td_cho
    van_ban, so_hieu, dv, cap = _chuan()
    bo = bo or _bo_cau_hoi()
    dong = []
    for tb, ds in bo.items():
        td = [_td_cho(x["gold"], van_ban, so_hieu, dv, cap, bool(x.get("phien_ban"))) for x in ds]
        diem = {pp: [_do(x["gold"], k, t) for x, k, t in zip(ds, kq[tb, pp], td)] for (b, pp) in kq if b == tb}
        tap = {tb: list(range(len(ds)))}
        for n in sorted({x["loai"] for x in ds}):
            tap[f"{tb} · {n}"] = [i for i, x in enumerate(ds) if x["loai"] == n]
        for t, chi in tap.items():
            nh = [ds[i]["loai"] for i in chi]
            for pp in diem:
                g = goc(pp) if callable(goc) else goc
                for d in ("R@5", "R@600t", "MRR"):
                    x = [diem[pp][i][d] for i in chi]
                    y = [diem[g][i][d] for i in chi]
                    h, lo, hi = cham.bootstrap_hieu(y, x, nhom=nh if t == tb else None)
                    dong.append({"tap": t, "n": len(chi), "pp": pp, "do_do": d, "gia_tri": round(float(np.mean(x)), 4),
                                 "so_voi": g, "hieu": round(h, 4), "ci_duoi": round(lo, 4), "ci_tren": round(hi, 4)})
    _ghi(ten_tep, dong)


# ─────────────────────────────── BM25 [10] ───────────────────────────────
class BM25:
    """Okapi BM25 (k1 = 1,2; b = 0,75), từ = chuỗi chữ-số viết thường. Đánh trên đúng chuỗi được nhúng (có tiền tố)."""

    def __init__(self, van_ban: list[str], k1: float = 1.2, b: float = 0.75):
        self.k1, self.b = k1, b
        tl = [re.findall(r"\w+", t.lower()) for t in van_ban]
        self.dl = np.array([len(x) for x in tl], dtype=np.float32)
        self.avg = float(self.dl.mean())
        self.post: dict[str, tuple[np.ndarray, np.ndarray]] = {}
        tam: dict[str, dict[int, int]] = {}
        for i, x in enumerate(tl):
            for w in x:
                d = tam.setdefault(w, {})
                d[i] = d.get(i, 0) + 1
        n = len(tl)
        self.idf = {}
        for w, d in tam.items():
            self.post[w] = (np.fromiter(d.keys(), np.int32), np.fromiter(d.values(), np.float32))
            self.idf[w] = float(np.log(1 + (n - len(d) + 0.5) / (len(d) + 0.5)))
        self.n = n

    def diem(self, q: str) -> np.ndarray:
        s = np.zeros(self.n, dtype=np.float32)
        for w in set(re.findall(r"\w+", q.lower())):
            if w in self.post:
                i, f = self.post[w]
                s[i] += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.dl[i] / self.avg))
        return s

    def tim(self, q: str, k: int) -> list[int]:
        s = self.diem(q)
        top = np.argpartition(-s, min(k, self.n - 1))[:k]
        return list(top[np.argsort(-s[top])])


_BM: dict[str, tuple[BM25, list[dict]]] = {}


def _bm(pp: str) -> tuple[BM25, list[dict]]:
    if pp not in _BM:
        _, cs = _nap(*NGUON[pp])
        cs = [c | {"end_nhung": c["end"]} for c in cs]     # BM25 đọc trọn chunk, không có giới hạn 512 token
        _BM[pp] = (BM25([c["text"] for c in cs]), cs)
    return _BM[pp]


def bm25() -> None:
    kq = {}
    for tb, ds in _bo_cau_hoi().items():
        for pp in NGUON:
            m, cs = _bm(pp)
            kq[tb, pp] = [[cs[i] for i in m.tim(x["question"], ch.K_UNG_VIEN)] for x in ds]
            print(tb, pp, flush=True)
    _bang_truy_hoi(kq, "bo_sung_bm25.csv")
    # đối chứng: đúng các chỉ mục đó với halong (phải ra lại số đã báo, ví dụ B R@5 = 0,791 trên 110 câu)
    from rag import nhung
    kq = {}
    for tb, ds in _bo_cau_hoi().items():
        v = nhung.nhung([x["question"] for x in ds])
        for pp in NGUON:
            m, cs = _nap(*NGUON[pp])
            s = v @ m.T
            kq[tb, pp] = [[cs[i] for i in np.argsort(-r)[:ch.K_UNG_VIEN]] for r in s]
    _bang_truy_hoi(kq, "bo_sung_halong.csv")


# ─────────────────────────────── mô hình nhúng thứ hai: BGE-M3 (5.4) ───────────────────────────────
# Chunk giữ nguyên (D và P10 vẫn cắt theo halong), chỉ đổi mô hình nhúng lúc truy hồi. Giới hạn 512 token như halong;
# hai mô hình cùng bộ tách từ XLM-R nên phần bị cắt của mỗi chunk cũng như nhau.
BGE = {"repo": "BAAI/bge-m3", "revision": "5617a9f61b028005a4858fdac845db406aefb181",
       "sha256": "b5e0ce3470abf5ef3831aa1bd5553b486803e83251590ab7ff35a117cf6aad38"}
BGE_MODEL = ch.GOC / "models" / "bge_m3"
BGE_INDEX = Path("E:/bge_m3")


def tai_bge() -> None:
    import hashlib
    from huggingface_hub import snapshot_download
    snapshot_download(BGE["repo"], revision=BGE["revision"], local_dir=BGE_MODEL,
                      allow_patterns=["*.json", "*.model", "pytorch_model.bin"], ignore_patterns=["onnx/*"])
    with open(BGE_MODEL / "pytorch_model.bin", "rb") as fh:
        h = hashlib.file_digest(fh, "sha256").hexdigest()
    assert h == BGE["sha256"], f"sai sha256: {h}"
    print("ok sha256")


def _mo_hinh_bge():
    import os
    import torch
    from sentence_transformers import SentenceTransformer
    tb = os.environ.get("NHUNG_DEVICE", "cpu")
    m = SentenceTransformer(str(BGE_MODEL), device=tb, model_kwargs={"dtype": torch.float16 if tb == "cuda" else torch.float32})
    m.max_seq_length = 512
    return m


def _nhung_bge(m, t: list[str], lo: int = 16) -> np.ndarray:
    return m.encode(t, batch_size=lo, convert_to_numpy=True, normalize_embeddings=True,
                    show_progress_bar=len(t) > 1000).astype(np.float32)


def _nap_bge(pp: str):
    _, cs = _nap(*NGUON[pp])
    m = np.load(BGE_INDEX / f"{NGUON[pp][1]}.npy")
    assert len(m) == len(cs)
    return m, cs


def _cau_hoi_bge() -> dict[str, np.ndarray]:
    d = np.load(BGE_INDEX / "cau_hoi.npz")
    return dict(zip(d["q"].tolist(), d["v"]))


def nhung_bge() -> None:
    BGE_INDEX.mkdir(exist_ok=True)
    m, bo, hoi = _mo_hinh_bge(), {}, _bo_cau_hoi()
    for pp, (_, ten) in NGUON.items():
        tep = BGE_INDEX / f"{ten}.npy"
        t = [c["text"] for c in _nap(*NGUON[pp])[1]]
        if tep.exists():
            bo.update(zip(t, np.load(tep)))
            continue
        moi = [x for x in dict.fromkeys(t) if x not in bo]
        print(f"{pp}: {len(t)} chunk, nhúng mới {len(moi)}", flush=True)
        if moi:
            bo.update(zip(moi, _nhung_bge(m, moi)))
        np.save(tep, np.stack([bo[x] for x in t]))
    q = list(dict.fromkeys(x["question"] for ds in [*hoi.values(), _nguoi()] for x in ds))
    np.savez(BGE_INDEX / "cau_hoi.npz", q=np.array(q), v=_nhung_bge(m, q))
    danh_gia_bge()


def danh_gia_bge() -> None:
    v, kq = _cau_hoi_bge(), {}
    bo = _bo_cau_hoi() | {"40 câu": _nguoi()}
    for pp in NGUON:
        m, cs = _nap_bge(pp)
        for tb, ds in bo.items():
            kq[tb, pp] = [[cs[i] for i in np.argsort(-(m @ v[x["question"]]))[:ch.K_UNG_VIEN]] for x in ds]
    _bang_truy_hoi(kq, "bo_sung_bge.csv", bo=bo)


def sinh_bge() -> None:
    from rag import truy_hoi
    v = _cau_hoi_bge()
    truy_hoi.nhung_cau_hoi = v.__getitem__
    _sinh("bo_sung_sinh_bge.jsonl", list(BIEN), _170(), _tim_dense(NGUON, _nap_bge))


# ─────────────────────────────── kho rộng (5.1) ───────────────────────────────
# vbpl.vn đã đổi giao diện nên crawl/vbpl.py không tải thêm được; dùng mọi văn bản đã tải và chuẩn hoá sẵn trong
# data/clean mà không nằm trong kho 80 (125 văn bản sau khi bỏ văn bản rỗng và trùng số hiệu, mọi loại kể cả văn bản hành chính, như một kho thật).
NGUON_R = {pp: (RONG / "index", f"{pp}_R_s0") for pp in ("A", "B", "C", "D", "KS")}


def _them() -> list:
    from chunking.base import Document, nap_van_ban
    cu = nap_van_ban()
    sh = {d.so_hieu for d in cu}
    co = {d.doc_id for d in cu}
    ra = []
    for p in sorted(ch.CLEAN.glob("*.txt")):
        if p.stem in co:
            continue
        m = json.loads((ch.RAW / f"{p.stem}.json").read_text(encoding="utf-8"))
        t = p.read_text(encoding="utf-8")
        if not t.split() or m["so_hieu"] in sh:
            continue
        ra.append(Document(doc_id=p.stem, so_hieu=m["so_hieu"], loai_van_ban=m["loai_van_ban"] or "",
                           trich_yeu=m["trich_yeu"] or "", text=t, nhom="them", meta=m))
    return ra


# Kho 400: kho 205 cộng 195 VBQPPL trung ương lấy bằng crawl/nguon_hf.py (nhiều ngành, từ 2010).
NGUON_R2 = {pp: (RONG / "index", f"{pp}_R2_s0") for pp in NGUON_R}


def _them2() -> list:
    from chunking.base import Document
    ra = []
    for m in csv.DictReader(open(RONG / "van_ban_them2.csv", encoding="utf-8")):
        ra.append(Document(doc_id=m["id"], so_hieu=m["so_hieu"], loai_van_ban=m["loai_van_ban"], trich_yeu=m["trich_yeu"],
                           text=(RONG / "them2" / "clean" / f"{m['id']}.txt").read_text(encoding="utf-8"),
                           nhom="them2", meta=m))
    return ra


def kho_400() -> None:
    kho_rong(_them2(), NGUON_R, NGUON_R2, None)


def kho_rong(docs=None, nen=None, dich=NGUON_R, ghi="van_ban_them.csv") -> None:
    from chunking import fixed, hybrid, semantic, sentence, structural
    from chunking.sentence import tach_cau
    from chunking.semantic import cum_cau
    from rag import chi_muc
    from thuc_nghiem import quet_tong as qt
    docs, nen = docs or _them(), nen or NGUON
    print(f"thêm {len(docs)} văn bản, {sum(len(d.text.split()) for d in docs)} từ", flush=True)
    (RONG / "index").mkdir(parents=True, exist_ok=True)
    if ghi:
        with open(RONG / ghi, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["doc_id", "so_hieu", "loai_van_ban", "hieu_luc", "so_tu"])
            for d in docs:
                w.writerow([d.doc_id, d.so_hieu, d.loai_van_ban, d.meta.get("hieu_luc"), len(d.text.split())])
    semantic.GIOI_HAN_GIAY = None
    semantic.chuan_bi(docs)
    cum = set()                       # KS: cụm 3 câu của đơn vị > 350 từ và của văn bản không chia Điều
    for d in docs:
        cau = tach_cau(d.text)
        for a, b in hybrid._don_vi_tang_cuoi(d):
            c = [(x, y) for x, y in cau if a <= x and y <= b]
            if c:
                cum.update(cum_cau(d.text, c))
        if qt._khong_dieu(d) and cau:
            cum.update(cum_cau(d.text, cau))
    idx = chi_muc.nhung_bo_dem(sorted(cum))
    hybrid._BANG = (np.memmap(chi_muc.CACHE, dtype=np.float32, mode="r").reshape(-1, chi_muc.DIM), idx)
    dung = {"A": lambda: [c for d in docs for c in fixed.chunk(d, 0)],
            "B": lambda: [c for d in docs for c in structural.chunk(d, 0)],
            "C": lambda: [c for d in docs for c in sentence.chunk(d, 0)],
            "D": lambda: [c for d in docs for c in semantic.chunk(d, 0)],
            "KS": lambda: qt.chunk_cau_hinh("KS", docs)}
    for pp, f in dung.items():
        thu, ten = dich[pp]
        if (thu / ten / "emb.f32").exists():
            print("có rồi:", ten)
            continue
        moi = [c.dict() for c in f()]
        m0, cs0 = _nap(*nen[pp])
        idx = chi_muc.nhung_bo_dem([c["text"] for c in moi])
        bo = np.memmap(chi_muc.CACHE, dtype=np.float32, mode="r").reshape(-1, chi_muc.DIM)
        m1 = np.stack([bo[idx[chi_muc.sha(c["text"])]] for c in moi])
        (thu / ten).mkdir(parents=True, exist_ok=True)
        chi_muc._ghi_chunks(thu / ten / "moi.jsonl", moi)
        cs1 = [json.loads(x) for x in open(thu / ten / "moi.jsonl", encoding="utf-8")]
        (thu / ten / "chunks.jsonl").write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cs0 + cs1),
                                               encoding="utf-8")
        np.concatenate([m0, m1]).astype(np.float32).tofile(thu / ten / "emb.f32")
        print(f"{ten}: {len(cs0)} + {len(cs1)} chunk", flush=True)


def danh_gia_400() -> None:
    """Ba cỡ kho 80, 205, 400 trên cùng câu hỏi; hiệu so với B cùng cỡ kho."""
    from rag import nhung
    kq = {}
    for tb, ds in _bo_cau_hoi().items():
        v = nhung.nhung([x["question"] for x in ds])
        for co, kho in ((80, NGUON), (205, NGUON_R), (400, NGUON_R2)):
            for pp in NGUON_R:
                m, cs = _nap(*kho[pp])
                s = v @ m.T
                kq[tb, f"{pp}|{co}"] = [[cs[i] for i in np.argsort(-r)[:ch.K_UNG_VIEN]] for r in s]
    _bang_truy_hoi(kq, "bo_sung_kho_400.csv", goc=lambda pp: "B|" + pp.split("|")[1])


def danh_gia_rong() -> None:
    from rag import nhung
    kq = {}
    for tb, ds in _bo_cau_hoi().items():
        v = nhung.nhung([x["question"] for x in ds])
        for pp in NGUON_R:
            for ten, nguon in ((pp, NGUON[pp]), (f"{pp} (kho rộng)", NGUON_R[pp])):
                m, cs = _nap(*nguon)
                s = v @ m.T
                kq[tb, ten] = [[cs[i] for i in np.argsort(-r)[:ch.K_UNG_VIEN]] for r in s]
    _bang_truy_hoi(kq, "bo_sung_kho_rong.csv", goc=lambda pp: pp.removesuffix(" (kho rộng)"))


# ─────────────────────────────── sinh câu trả lời ───────────────────────────────
# Biến = "<phương pháp>·<lời nhắc>" như sinh_tong: B·goc, B+·goc, AH·goc, KS·N (KS kèm nhãn nguồn, lời nhắc gốc).
BIEN = {"B·goc": "B", "B+·goc": "B", "AH·goc": "A gắn nhãn", "KS·N": "KS"}


def _tim_dense(nguon: dict, nap=None):
    cache = {}

    def tim(idx: str, v, k: int = 10):
        pp = idx.removesuffix("_s0")
        if pp not in cache:
            cache[pp] = nap(BIEN_PP[pp]) if nap else _nap(*nguon[BIEN_PP[pp]])
        m, cs = cache[pp]
        s = m @ v
        top = np.argpartition(-s, min(k, len(s) - 1))[:k]
        return [(cs[i], float(s[i])) for i in top[np.argsort(-s[top])]]
    return tim


def _tim_bm25(idx: str, q: str, k: int = 10):
    m, cs = _bm(BIEN_PP[idx.removesuffix("_s0")])
    s = m.diem(q)
    top = m.tim(q, k)
    return [(cs[i], float(s[i])) for i in top]


BIEN_PP = {"B": "B", "B+": "B", "AH": "A gắn nhãn", "KS": "KS"}


def _sinh(tep: str, bien: list[str], ds: list[dict], tim, bm25: bool = False) -> None:
    from rag import truy_hoi
    from thuc_nghiem import sinh_tong as st
    st.CHUNK = {k: k for k in BIEN_PP}
    st.TRA_LOI, st._cau_hoi = RA / tep, (lambda: ds)
    truy_hoi.MO_RONG_DIEU += ("B+_s0",)
    truy_hoi.tim = tim
    if bm25:
        truy_hoi.nhung_cau_hoi = lambda q: q
    st.chay_sinh(bien)


def _170() -> list[dict]:
    return _bo_cau_hoi()["170 câu"]


def _85() -> list[dict]:
    """Tập đại diện: một nửa mỗi nhóm của bộ 170 (làm tròn lên), chọn ngẫu nhiên seed 2028."""
    rng = random.Random(SEED)
    ra = []
    for n in sorted({x["loai"] for x in _170()}):
        x = sorted((q for q in _170() if q["loai"] == n), key=lambda q: q["qid"])
        ra += rng.sample(x, (len(x) + 1) // 2)
    return sorted(ra, key=lambda q: q["qid"])


def _nguoi() -> list[dict]:
    """Bộ câu hỏi viết theo tình huống đời thường trên 40 đoạn gold mới (eval/cau_hoi_nguoi/mau.csv), bỏ dòng trống."""
    from chunking.base import nap_van_ban
    vb = {d.doc_id: d for d in nap_van_ban()}
    ra = []
    for r in csv.DictReader(open(ch.GOC / "eval/cau_hoi_nguoi/mau.csv", encoding="utf-8-sig")):
        if not r["cau_hoi"].strip():
            continue
        m = re.match(r"(?:khoản (\d+) )?Điều (\d+)", r["vi_tri"])
        g = {"so_hieu": r["so_hieu"], "dieu": int(m[2]) if m else None, "khoan": int(m[1]) if m and m[1] else None,
             "diem": None, "doc_id": r["doc_id"], "start": int(r["start"]), "end": int(r["end"])}
        ra.append({"qid": r["id"], "question": r["cau_hoi"].strip(), "gold": [g], "phien_ban": False, "phien_ban_cu": [],
                   "loai": "khoan" if m else "khong_co_dieu", "bo": "tinh_huong", "nguyen_van": vb[r["doc_id"]].text[g["start"]:g["end"]]})
    return ra


def _trung_tu(q: str, doan: str) -> float:
    """Tỷ lệ từ của câu hỏi (≥ 2 ký tự) xuất hiện trong đoạn gold."""
    t = [w for w in re.findall(r"\w+", q.lower()) if len(w) > 1]
    d = _tu(doan)
    return sum(w in d for w in t) / max(len(t), 1)


def nguoi_truy_hoi() -> None:
    from rag import nhung
    from chunking.base import nap_van_ban
    ds = _nguoi()
    vb = {d.doc_id: d.text for d in nap_van_ban()}
    bo = {"viết theo tình huống": ds, "170 câu (LLM viết)": _170()}
    for tb, x in bo.items():
        tl = [_trung_tu(q["question"], "\n".join(vb[g["doc_id"]][g["start"]:g["end"]] for g in q["gold"])) for q in x]
        print(f"trùng từ {tb}: {np.mean(tl):.3f} (n = {len(x)})")
    kq = {}
    for tb, x in bo.items():
        v = nhung.nhung([q["question"] for q in x])
        for pp in ("A gắn nhãn", "B", "KS"):
            m, cs = _nap(*NGUON[pp])
            kq[tb, pp] = [[cs[i] for i in np.argsort(-r)[:ch.K_UNG_VIEN]] for r in v @ m.T]
            m25, cs25 = _bm(pp)
            kq[tb, f"{pp} (BM25)"] = [[cs25[i] for i in m25.tim(q["question"], ch.K_UNG_VIEN)] for q in x]
    _bang_truy_hoi(kq, "bo_sung_nguoi_truy_hoi.csv", goc=lambda pp: "B (BM25)" if "BM25" in pp else "B", bo=bo)


def sinh_nguoi() -> None:
    _sinh("bo_sung_sinh_nguoi.jsonl", ["B·goc", "AH·goc", "KS·N"], _nguoi(), _tim_dense(NGUON))


def cham_nguoi() -> None:
    from eval import cham as cb
    _nap_so_hieu()
    rows = _doc(RA / "bo_sung_sinh_nguoi.jsonl")
    S = _diem(rows)
    loai = {x["qid"]: x["loai"] for x in _nguoi()}
    dong = []
    for (b, m), d in S.items():
        q = sorted(d)
        x = [d[i] for i in q]
        ra = {"bien": b, "muc": m, "n": len(q), "diem": round(float(np.mean(x)), 4),
              "tu_choi": round(float(np.mean([("Không đủ căn cứ" in r["tra_loi"]) for r in rows if r["bien"] == b])), 4)}
        if b != "B·goc":
            y = [S["B·goc", m][i] for i in q]
            h, lo, hi = cb.bootstrap_hieu(y, x, nhom=[loai[i] for i in q])
            ra |= {"so_voi_B": round(h, 4), "ci": f"[{lo:+.3f}; {hi:+.3f}]", "p": round(cb.mcnemar(y, x), 4)}
        dong.append(ra)
    _ghi("bo_sung_nguoi_sinh.csv", dong)


def sinh_bm25() -> None:
    _sinh("bo_sung_sinh_bm25.jsonl", ["B·goc", "AH·goc", "KS·N"], _170(), _tim_bm25, bm25=True)


def sinh_rong() -> None:
    _sinh("bo_sung_sinh_rong.jsonl", ["B·goc", "B+·goc", "KS·N"], _170(), _tim_dense(NGUON_R))


def sinh_400() -> None:
    from rag import truy_hoi
    truy_hoi._VAN_BAN.update({d.doc_id: d.text for d in _them2()})      # B+ mở rộng lên Điều cần nguyên văn
    _sinh("bo_sung_sinh_400.jsonl", ["B·goc", "B+·goc", "KS·N"], _170(), _tim_dense(NGUON_R2))


def sinh_8b() -> None:
    _sinh("bo_sung_sinh_8b.jsonl", list(BIEN), _85(), _tim_dense(NGUON))


def sinh_4bkm() -> None:
    _sinh("bo_sung_sinh_4bkm.jsonl", list(BIEN), _85(), _tim_dense(NGUON))


# ─────────────────────────────── chấm trích dẫn ───────────────────────────────
TEP_SINH = {"BM25": "bo_sung_sinh_bm25.jsonl", "BGE-M3": "bo_sung_sinh_bge.jsonl", "kho rộng": "bo_sung_sinh_rong.jsonl", "kho 400": "bo_sung_sinh_400.jsonl",
            "Qwen3-8B Q4_K_M": "bo_sung_sinh_8b.jsonl", "Qwen3-4B Q4_K_M": "bo_sung_sinh_4bkm.jsonl"}


def _doc(p: Path) -> list[dict]:
    return [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()] if p.exists() else []


def _nap_so_hieu() -> None:
    from eval import cham_trich_dan as ct, trich_dan
    for thu, ten in list(NGUON.values()) + list(NGUON_R.values()) + list(NGUON_R2.values()):
        if not (thu / ten / "chunks.jsonl").exists():
            continue
        for c in _doc(thu / ten / "chunks.jsonl"):
            k = trich_dan.khoa_tu_chuoi(c["so_hieu"])
            if k:
                ct._SH_CHUNK[c["chunk_id"]] = k
                if c["chunk_id"].startswith("B:"):          # bộ 170 gốc sinh trên T350W (trùng khít B)
                    ct._SH_CHUNK[c["chunk_id"].replace("B:", "T350W:", 1)] = k


def _diem(rows: list[dict]) -> dict[tuple[str, str], dict[str, float]]:
    """{(biến, mức): {qid: 0/1}} — trích dẫn đúng hoàn toàn ở mức Điều và mức khoản."""
    from eval import cham_trich_dan as ct
    from eval.chay_truy_hoi import _td_cho
    vb, sh, dv, cap = _chuan()
    S = {}
    for r in rows:
        td = _td_cho(r["gold"], vb, sh, dv, cap, r["phien_ban"])
        for m in ("dieu", "khoan"):
            S.setdefault((r["bien"], m), {})[r["qid"]] = ct.cham_mot(r, m, td)["toan_phan"]
    return S


def cham() -> None:
    from eval import cham as cb
    _nap_so_hieu()
    goc = [r for r in _doc(RA / "kiem_tra_sinh.jsonl") if r["bien"] in ("B·goc", "KS·N")]
    goc += [r for r in _doc(RA / "phan_bien_170.jsonl") if r["bien"] in ("B+·goc", "AH·goc")]
    G = _diem(goc)
    loai = {x["qid"]: x["loai"] for x in _170()}
    dong = []
    for dk, tep in TEP_SINH.items():
        rows = _doc(RA / tep)
        if not rows:
            continue
        S = _diem(rows)
        for (b, m), d in S.items():
            q = sorted(d)
            if len(q) < len({r["qid"] for r in rows}):
                continue                                    # biến chưa sinh xong
            x = [d[i] for i in q]
            ra = {"dieu_kien": dk, "bien": b, "muc": m, "n": len(q), "diem": round(float(np.mean(x)), 4)}
            for nhan, y in (("so_voi_B_cung_dieu_kien", [S["B·goc", m][i] for i in q] if ("B·goc", m) in S else None),
                            ("so_voi_ban_goc", [G[b, m][i] for i in q])):
                if y is None or b == "B·goc" and nhan.startswith("so_voi_B"):
                    continue
                h, lo, hi = cb.bootstrap_hieu(y, x, nhom=[loai[i] for i in q])
                ra |= {f"{nhan}": round(h, 4), f"{nhan}_ci": f"[{lo:+.3f}; {hi:+.3f}]",
                       f"{nhan}_p": round(cb.mcnemar(y, x), 4), f"{nhan}_goc": round(float(np.mean(y)), 4)}
            dong.append(ra)
    with open(RA / "bo_sung_sinh.csv", "w", newline="", encoding="utf-8") as fh:
        k = list(dict.fromkeys(x for d in dong for x in d))
        w = csv.DictWriter(fh, k)
        w.writeheader()
        w.writerows(dong)
    for d in dong:
        print(d)


def _holm(p: list[float]) -> list[float]:
    o = sorted(range(len(p)), key=lambda i: p[i])
    ra, m = [0.0] * len(p), 0.0
    for r, i in enumerate(o):
        m = max(m, min(1.0, (len(p) - r) * p[i]))
        ra[i] = m
    return ra


def hieu_chinh() -> None:
    """Holm cho hai họ so sánh trích dẫn mức Điều (McNemar): bộ kiểm tra 170 câu, và bộ chính 110 câu (mục 4.3)."""
    from eval import cham as cb
    _nap_so_hieu()
    rows = _doc(RA / "kiem_tra_sinh.jsonl") + _doc(RA / "phan_bien_170.jsonl")
    S = _diem(rows)
    B = S["B·goc", "dieu"]
    q = sorted(B)
    dong = []
    for b in ("A·goc", "B+·goc", "AH·goc", "DH·goc", "KS·P1", "KS·P1N", "KS·N"):
        x, y = [S[b, "dieu"][i] for i in q], [B[i] for i in q]
        dong.append({"ho": "bộ kiểm tra 170 câu", "so_sanh": f"{b} so với B", "diem": round(float(np.mean(x)), 4),
                     "doi_chung": round(float(np.mean(y)), 4), "p": cb.mcnemar(x, y)})
    for r in csv.DictReader(open(RA / "phan_bien_nhan.csv", encoding="utf-8")):
        if r["muc"] == "dieu":
            dong.append({"ho": "bộ chính 110 câu (mục 4.3)", "so_sanh": f"{r['tu']} so với {r['sang']}",
                         "diem": float(r["tu_diem"]), "doi_chung": float(r["sang_diem"]), "p": float(r["mcnemar_p"])})
    for ho in dict.fromkeys(d["ho"] for d in dong):
        x = [d for d in dong if d["ho"] == ho]
        for d, h in zip(x, _holm([d["p"] for d in x])):
            d["p"], d["p_holm"] = round(d["p"], 4), round(h, 4)
    _ghi("bo_sung_holm.csv", dong)


# ─────────────────────────────── chấm nội dung câu trả lời (mục 4.10) ───────────────────────────────
ND = RA / "noi_dung"


def _wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return 0.0, 0.0
    p = k / n
    t = z * ((p * (1 - p) + z * z / (4 * n)) / n) ** 0.5
    return (p + z * z / (2 * n) - t) / (1 + z * z / n), (p + z * z / (2 * n) + t) / (1 + z * z / n)


def _kappa(a: list[int], b: list[int], k: int = 3) -> float:
    """Cohen kappa có trọng số tuyến tính trên thang 0..k-1."""
    n = len(a)
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[x, y] += 1
    E = np.outer(O.sum(1), O.sum(0)) / n
    W = np.abs(np.subtract.outer(range(k), range(k))) / (k - 1)
    return float(1 - (W * O).sum() / (W * E).sum())


def noi_dung() -> None:
    """Gộp điểm đúng/đủ (thang 0–2) Claude chấm theo gold cho 4 biến × 170 câu; nếu người đã chấm 50 câu thì đo độ khớp."""
    from eval import cham as cb
    khoa = json.load(open(ND / "khoa.json", encoding="utf-8"))
    d = {khoa[r["id"]][1]: {} for r in _doc(ND / "cham_claude.jsonl")}
    for r in _doc(ND / "cham_claude.jsonl"):
        q, b = khoa[r["id"]]
        d[b][q] = (r["dung"], r["du"])
    loai = {x["qid"]: x["loai"] for x in _170()}
    q = sorted(loai)
    dong = []
    for b in ("B·goc", "B+·goc", "AH·goc", "KS·N"):
        for j, td in enumerate(("dung", "du")):
            x = [d[b][i][j] / 2 for i in q]
            ra = {"bien": b, "tieu_chi": td, "n": len(q), "diem_tb": round(float(np.mean(x)), 4),
                  "ty_le_2": round(float(np.mean([v == 1 for v in x])), 4)}
            for g in dict.fromkeys(loai[i] for i in q):
                ra[f"nhom_{g}"] = round(float(np.mean([d[b][i][j] / 2 for i in q if loai[i] == g])), 3)
            if b != "B·goc":
                y = [d["B·goc"][i][j] / 2 for i in q]
                h, lo, hi = cb.bootstrap_hieu(y, x, nhom=[loai[i] for i in q])
                ra |= {"so_voi_B": round(h, 4), "ci": f"[{lo:+.3f}; {hi:+.3f}]"}
            dong.append(ra)
    _ghi("bo_sung_noi_dung.csv", dong)
    # độ khớp với người chấm (eval/cham_nguoi/mau.csv, khoá eval/cham_nguoi/khoa.json)
    thu = ch.GOC / "eval" / "cham_nguoi"
    nguoi = [r for r in csv.DictReader(open(thu / "mau.csv", encoding="utf-8-sig")) if r["dung_0_2"].strip()]
    if not nguoi:
        print("người chưa chấm eval/cham_nguoi/mau.csv")
        return
    kn = json.load(open(thu / "khoa.json", encoding="utf-8"))
    kq = []
    for j, (td, cot) in enumerate((("dung", "dung_0_2"), ("du", "du_0_2"))):
        a = [int(r[cot]) for r in nguoi]
        c = [d[kn[r["id"]][1]][kn[r["id"]][0]][j] for r in nguoi]
        k = sum(x == y for x, y in zip(a, c))
        lo, hi = _wilson(k, len(a))
        kq.append({"tieu_chi": td, "n": len(a), "khop_hoan_toan": round(k / len(a), 4),
                   "wilson": f"[{lo:.3f}; {hi:.3f}]", "kappa_tuyen_tinh": round(_kappa(a, c), 4),
                   "nguoi_tb": round(float(np.mean(a)) / 2, 4), "claude_tb": round(float(np.mean(c)) / 2, 4)})
    _ghi("bo_sung_do_khop.csv", kq)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc")
    globals()[ap.parse_args().buoc]()
