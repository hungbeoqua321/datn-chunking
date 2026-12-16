"""Lấy thêm VBQPPL cấp trung ương cho kho 400 văn bản (mục 4.8), từ bộ HuggingFace th1nhng0/vietnamese-legal-documents
(Thịnh Ngô, crawl từ vbpl.vn, CC-BY-4.0). Dùng vì vbpl.vn chặn truy cập tự động (403).

Chỉ tải metadata.parquet (15 MB) và đọc vài khối của content.parquet bằng HTTP Range, không tải cả 785 MB.
Lưu riêng ở E:/kho_rong/them2, không ghi vào data/ để kho 80 và kho 205 giữ nguyên.

Chọn theo luật cố định (seed 2028), không xem câu hỏi hay kết quả: ban hành từ 2010, có ít nhất 3 Điều, 300–30.000 từ,
số hiệu chưa có trong kho 205; hạn ngạch theo loại, trong mỗi loại lần lượt lấy mỗi ngành một văn bản.

    python -m crawl.nguon_hf
"""
import csv
import io
import json
import random
import re
from pathlib import Path

import requests

import cau_hinh as ch

BAN = "8977887f17be2defae4c5171d55562e1cde7d695"
URL = f"https://huggingface.co/datasets/th1nhng0/vietnamese-legal-documents/resolve/{BAN}/data/"
RONG = Path("E:/kho_rong")
THU = RONG / "them2"
KHOI = (4, 9, 16, 21)                       # khối đọc của content.parquet (5.000 văn bản mỗi khối)
HAN = {"Thông tư": 70, "Nghị định": 55, "Quyết định": 25, "Luật": 20, "Nghị quyết": 15, "Thông tư liên tịch": 10}
SEED = 2028


class TepXa(io.RawIOBase):
    """Tệp chỉ đọc qua HTTP Range cho pyarrow."""

    def __init__(self, url: str):
        self.url, self.s, self.p = url, requests.Session(), 0
        r = self.s.get(url, headers={"Range": "bytes=0-0"}, timeout=60)
        r.raise_for_status()
        self.n = int(r.headers["Content-Range"].split("/")[1])

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.p

    def seek(self, o, w=0):
        self.p = {0: o, 1: self.p + o, 2: self.n + o}[w]
        return self.p

    def read(self, k=-1):
        k = self.n - self.p if k < 0 else min(k, self.n - self.p)
        if k <= 0:
            return b""
        r = self.s.get(self.url, headers={"Range": f"bytes={self.p}-{self.p + k - 1}"}, timeout=300)
        r.raise_for_status()
        self.p += len(r.content)
        return r.content

    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)


def _sh(s) -> str:
    return re.sub(r"\s+", "", str(s or "")).upper().replace("Ð", "Đ")


def main() -> None:
    import pandas as pd
    import pyarrow.parquet as pq

    from crawl import chuan_hoa as chh
    for t in ("raw", "clean", "clean_full"):
        (THU / t).mkdir(parents=True, exist_ok=True)
    pm = THU / "metadata.parquet"
    if not pm.exists():
        r = requests.get(URL + "metadata.parquet", timeout=300)
        r.raise_for_status()
        pm.write_bytes(r.content)
    m = pd.read_parquet(pm).drop_duplicates("id").set_index("id")
    m = m[m.pham_vi.isin(["Trung ương", "Toàn quốc"]) & m.loai_van_ban.isin(list(HAN))
          & (m.ngay_ban_hanh.str[-4:] >= "2010")]
    da = {_sh(r["so_hieu"]) for r in csv.DictReader(open(ch.MANIFEST, encoding="utf-8"))}
    da |= {_sh(r["so_hieu"]) for r in csv.DictReader(open(RONG / "van_ban_them.csv", encoding="utf-8"))}
    f = pq.ParquetFile(TepXa(URL + "content.parquet"))
    html = {}
    for g in KHOI:
        t = f.read_row_group(g)
        for i, h in zip(t["id"].to_pylist(), t["content_html"].to_pylist()):
            if h and i in m.index and _sh(m.at[i, "so_ky_hieu"]) not in da:
                html[i] = h
        print(f"khối {g}: cộng dồn {len(html)} ứng viên", flush=True)

    ch.RAW, ch.CLEAN, ch.CLEAN_FULL = THU / "raw", THU / "clean", THU / "clean_full"
    rng = random.Random(SEED)
    chon = []
    for loai, can in HAN.items():
        nganh: dict[str, list[str]] = {}
        for i in sorted(x for x in html if m.at[x, "loai_van_ban"] == loai):
            n = m.at[i, "nganh"]
            nganh.setdefault(n.split(",")[0].strip() if isinstance(n, str) else "Chưa phân loại", []).append(i)
        for v in nganh.values():
            rng.shuffle(v)
        vong, lay = sorted(nganh), 0
        rng.shuffle(vong)
        while lay < can and any(nganh.values()):
            for n in vong:
                while nganh[n] and lay < can:
                    i = nganh[n].pop()
                    so = _sh(m.at[i, "so_ky_hieu"])
                    if not so or so in da:
                        continue
                    (ch.RAW / f"{i}.html").write_text(html[i], encoding="utf-8")
                    tk = chh.xu_ly(i)
                    if tk["so_dieu"] < 3 or not 300 <= tk["so_tu"] <= 30000:
                        for p in (ch.RAW / f"{i}.html", ch.CLEAN / f"{i}.txt", ch.CLEAN_FULL / f"{i}.txt"):
                            p.unlink()
                        continue
                    da.add(so)
                    r = m.loc[i]
                    meta = {"id": i, "so_hieu": r.so_ky_hieu.strip(), "loai_van_ban": loai, "trich_yeu": str(r.title),
                            "ngay_ban_hanh": r.ngay_ban_hanh, "hieu_luc": r.tinh_trang_hieu_luc, "nganh": n,
                            "nguon": f"hf:th1nhng0/vietnamese-legal-documents@{BAN[:8]}"}
                    (ch.RAW / f"{i}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
                    chon.append(meta | {k: tk[k] for k in ("so_tu", "so_dieu", "co_chuong", "co_muc")})
                    lay += 1
                    break
        print(f"{loai}: {lay}/{can}", flush=True)
    for dich in (RONG / "van_ban_them2.csv", ch.GOC / "thuc_nghiem" / "ket_qua" / "bo_sung_van_ban_400.csv"):
        with open(dich, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, list(chon[0]))
            w.writeheader()
            w.writerows(chon)
    print(len(chon), "văn bản,", sum(c["so_tu"] for c in chon), "từ,", len({c["nganh"] for c in chon}), "ngành")


if __name__ == "__main__":
    main()
