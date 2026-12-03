"""Bộ câu hỏi KIỂM TRA ĐỘC LẬP: câu mới trên cùng kho 80 văn bản, không trùng đoạn nào của bộ chính.

Mục đích: cấu hình tốt nhất (docs/do_an_rut_gon.md mục 5.3) được chọn trên chính 110 câu + 21 câu đơn vị dài, nên con
số có thể lạc quan. Bộ này đo lại B và cấu hình được chọn trên câu CHƯA TỪNG dùng để chọn.

Dùng lại nguyên bộ chọn gold và bộ viết câu hỏi của bước 4 (eval/tao_cau_hoi.py, eval/duyet.py), chỉ khác:
  - seed 2027 (bộ chính 2026);
  - loại mọi ứng viên có gold CHỒNG LÊN gold của bộ chính (eval/questions.jsonl, kể cả bản cũ) và bộ chunk con
    (eval/manh_con.draft.jsonl);
  - chỉ tiêu lớn hơn ở các nhóm mỏng; thêm nhóm don_vi_dai: 1–3 câu trọn nằm trong đơn vị tầng cuối mà B còn phải
    tách (> 350 từ sau Điều/khoản/điểm) — đúng chỗ P10 thay cửa sổ 300 từ.
Mô hình chỉ viết câu hỏi; NGƯỜI duyệt từng câu (GIỮ / XOÁ / sửa câu chữ) trong file review như bộ chính.

    python -m eval.bo_kiem_tra --chon          # chọn gold → eval/kiem_tra_doc_lap/gold.draft.jsonl (không cần LLM)
    python -m eval.bo_kiem_tra                 # + viết câu hỏi bằng llama-server → questions.draft.jsonl, questions.review.md
    python -m eval.bo_kiem_tra --chot          # sau khi duyệt tay → eval/kiem_tra_doc_lap/questions.jsonl
"""
import argparse
import json
import random

import cau_hinh as ch
from chunking import hybrid
from chunking.base import nap_van_ban
from eval import duyet, tao_cau_hoi as tc
from eval.don_vi import chi_muc

SEED = 2027
THU_MUC = ch.GOC / "eval" / "kiem_tra_doc_lap"
GOLD = THU_MUC / "gold.draft.jsonl"
CAN = {"don_gian": 50, "xuyen_khoan": 25, "dan_chieu": 20, "dieu_dai": 25, "khong_co_dieu": 25, "don_vi_dai": 30}
DU_PHONG = 0.2
SO_QID = 501  # q501… để không lẫn với q001–q160 của bộ chính
TRUNG_LAP_GOC = dict(duyet.TRUNG_LAP)  # chỉ tiêu của bộ chính, lấy trước khi _tro_duong_dan đổi duyet.TRUNG_LAP


def _da_dung() -> dict[str, list[tuple[int, int]]]:
    dung: dict[str, list] = {}
    for tep in ("eval/questions.jsonl", "eval/manh_con.draft.jsonl"):
        for x in map(json.loads, (ch.GOC / tep).read_text(encoding="utf-8").splitlines()):
            for g in x["gold"] + x.get("phien_ban_cu", []):
                dung.setdefault(g["doc_id"], []).append((g["start"], g["end"]))
    return dung


def _chong(x: dict, dung: dict) -> bool:
    return any(a < g["end"] and g["start"] < b for g in x["gold"] for a, b in dung.get(g["doc_id"], []))


def _don_vi_dai(dung: dict, rng) -> list[dict]:
    """1–3 câu trọn trong đơn vị tầng cuối B còn phải tách; ≤ 2 câu/đơn vị, ≤ 4 câu/văn bản."""
    ra = []
    docs = nap_van_ban()
    ung = []
    for d in docs:
        cm = chi_muc(d)
        dau = tc._dau_don_vi(cm)
        for a, b in hybrid._don_vi_tang_cuoi(d):
            u = next((v for v in cm["dieu"] if v.start <= a < v.end), None)
            if u is not None:
                ung.append((d, cm, dau, u, a, b))
    rng.shuffle(ung)
    for d, cm, dau, u, a, b in ung * 2:
        if sum(x["gold"][0]["doc_id"] == d.doc_id for x in ra) >= 4 or \
                sum(x["_dv"] == (d.doc_id, a) for x in ra) >= 2:
            continue
        sp = tc.span_trung_lap(d.text, a, b, dau, rng, tranh=dung.get(d.doc_id, []))
        if sp:
            ra.append({"loai": "don_vi_dai", "gold": [tc._gold(tc._don_vi_span(cm, u, *sp))], "nguon_chon": "trung_lap",
                       "trung_lap": True, "_dv": (d.doc_id, a)})
            dung.setdefault(d.doc_id, []).append(sp)
    return ra


def chon() -> list[dict]:
    dung = _da_dung()
    tc.SEED = SEED
    tc.SO_CAU = {k: v * 2 for k, v in tc.SO_CAU.items()}          # lấy dư ứng viên rồi lọc chồng lấn
    tc.TRUNG_LAP = {k: v * 3 for k, v in TRUNG_LAP_GOC.items()}
    cau_truc = [x for x in tc.chon_gold() if not _chong(x, dung)]
    for x in cau_truc:
        x.setdefault("trung_lap", False)
        for g in x["gold"]:
            dung.setdefault(g["doc_id"], []).append((g["start"], g["end"]))
    da_co = [{"gold": [{"doc_id": k, "start": a, "end": b} for a, b in v]} for k, v in dung.items()]
    trung_lap = [x for x in tc.chon_trung_lap(da_co) if not _chong(x, _da_dung())]
    for x in trung_lap:
        for g in x["gold"]:
            dung.setdefault(g["doc_id"], []).append((g["start"], g["end"]))
    dvd = _don_vi_dai(dung, random.Random(SEED + 2))
    rng = random.Random(SEED + 3)
    ra = []
    for loai, n in CAN.items():
        tl = [x for x in trung_lap + dvd if x["loai"] == loai]
        ct = [x for x in cau_truc if x["loai"] == loai]
        rng.shuffle(tl)
        rng.shuffle(ct)
        # xen kẽ trung lập / cấu trúc để phần GIỮ có cả hai loại gold; trung lập đứng trước
        tron = [y for p in zip(tl, ct) for y in p] + tl[len(ct):] + ct[len(tl):]
        tron = tron[:round(n * (1 + DU_PHONG))]
        for i, x in enumerate(tron):
            x.pop("_dv", None)
            x["du_phong"] = i >= n
            x["b_parse_ok"] = all(g.get("b_parse_ok", True) is not False for g in x["gold"])
        ra += tron
        if len(tron) < n:
            print(f"CẢNH BÁO: {loai} chỉ có {len(tron)}/{n} ứng viên không chồng bộ chính")
    for i, x in enumerate(ra, SO_QID):
        x["qid"] = f"q{i}"
    return ra


def _tro_duong_dan() -> None:
    """Trỏ bộ viết câu hỏi và bộ duyệt của bước 4 sang thư mục của bộ kiểm tra."""
    tc.NHAP = duyet.NHAP = THU_MUC / "questions.draft.jsonl"
    duyet.DUYET = THU_MUC / "questions.review.md"
    duyet.ANH_CHUP = THU_MUC / "questions.review.lan_xuat_truoc.md"
    duyet.CHOT = THU_MUC / "questions.jsonl"
    duyet.CAN = CAN
    duyet.TRUNG_LAP = {k: 0 for k in CAN}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chon", action="store_true", help="chỉ chọn gold, không gọi LLM")
    ap.add_argument("--chot", action="store_true", help="đọc file review đã duyệt tay → questions.jsonl")
    a = ap.parse_args()
    THU_MUC.mkdir(exist_ok=True)
    _tro_duong_dan()
    if a.chot:
        duyet.chot()
        return
    if not GOLD.exists():
        GOLD.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in chon()) + "\n", encoding="utf-8")
    ds = [json.loads(x) for x in GOLD.read_text(encoding="utf-8").splitlines() if x.strip()]
    for loai in CAN:
        x = [y for y in ds if y["loai"] == loai]
        print(f"{loai:14s} {sum(not y['du_phong'] for y in x):3d} giữ + {sum(y['du_phong'] for y in x):2d} dự phòng | "
              f"trung lập {sum(bool(y.get('trung_lap')) for y in x):3d} | "
              f"{len({y['gold'][-1]['doc_id'] for y in x})} văn bản")
    vb = {g["doc_id"] for y in ds for g in y["gold"]}
    print(f"{len(ds)} gold trên {len(vb)} văn bản")
    if a.chon:
        return
    from rag import sinh
    try:
        tc.viet_cau_hoi(ds)
    finally:
        sinh.xuat_thong_ke_token()
    duyet.xuat_duyet()


if __name__ == "__main__":
    main()
