"""Các phép kiểm khi rà soát báo cáo. Chỉ tính lại từ kết quả đã có, không sinh câu trả lời mới.

    python -m thuc_nghiem.ra_soat cum         # bootstrap lấy mẫu theo văn bản thay vì theo câu → ket_qua/ra_soat_cum.csv
    python -m thuc_nghiem.ra_soat bo_boc      # precision/recall/F1 theo từng trích dẫn của bộ bóc → ket_qua/ra_soat_bo_boc.csv
    python -m thuc_nghiem.ra_soat trung_dieu  # số Điều mà bộ 170 câu dùng chung với bộ chính, bộ chunk con
"""
import argparse
import csv
import json
import random

import cau_hinh as ch
from eval import ap_nhan, cham as cb, cham_trich_dan as ct, pilot, trich_dan

RA = ch.GOC / "thuc_nghiem" / "ket_qua"


def _doc(p) -> list[dict]:
    return [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]


def _ghi(ten: str, dong: list[dict]) -> None:
    with open(RA / ten, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    for d in dong:
        print(d)


def cum() -> None:
    """Các so sánh chính, khoảng tin cậy theo câu (phân tầng theo nhóm) đặt cạnh khoảng tin cậy theo cụm văn bản."""
    from eval.chay_truy_hoi import _td_cho
    from thuc_nghiem import bo_sung as bs
    from thuc_nghiem import phan_bien as pb
    vb, sh, dv, cap = bs._chuan()
    bs._nap_so_hieu()
    ct.nap_so_hieu_chunk(["A_s0", "A_H_s0", "Btru_s0", "B_s0", "C_s0", "C_H_s0", "D_s0", "D_H_s0"])
    dong = []

    def so(bo, do_do, a, b, x, y, q, loai, van_ban):
        n = {}
        for i in q:
            n.setdefault(van_ban[i], []).append(i)
        xs, ys = [x[i] for i in q], [y[i] for i in q]
        h, lo, hi = cb.bootstrap_hieu(xs, ys, nhom=[loai[i] for i in q], lan=10000)
        _, clo, chi = cb.bootstrap_hieu(xs, ys, cum=[van_ban[i] for i in q], lan=10000)
        dong.append({"bo": bo, "do_do": do_do, "so_sanh": f"{a} − {b}", "so_cau": len(q), "so_van_ban": len(n),
                     "hieu": round(h, 4), "ci_theo_cau": f"[{lo:+.3f}; {hi:+.3f}]",
                     "ci_theo_van_ban": f"[{clo:+.3f}; {chi:+.3f}]", "con_y_nghia": bool(clo > 0 or chi < 0)})

    # bộ chính 110 câu
    Q = {q["qid"]: q for q in _doc(ch.GOC / "eval/questions.jsonl")}
    loai, van_ban = {i: q["loai"] for i, q in Q.items()}, {i: q["gold"][0]["doc_id"] for i, q in Q.items()}
    S = {}
    for r in _doc(ch.RESULTS / "local_gpu/chi_tiet_cau.jsonl"):
        if r["bo"] == "chinh":
            for k in ("R@5", "MRR", "dieu_toan_phan", "khoan_toan_phan"):
                S.setdefault((r["pp"], k), {})[r["qid"]] = r[k]
    for r in _doc(RA / "phan_bien_nhan.jsonl"):
        td = _td_cho(r["gold"], vb, sh, dv, cap, r["phien_ban"])
        for m in ("dieu", "khoan"):
            S.setdefault((pb.BIEN[r["bien"]], f"{m}_toan_phan"), {})[r["qid"]] = ct.cham_mot(r, m, td)["toan_phan"]
    q = sorted(Q)
    for k, ds in (("R@5", ("A", "C", "D")), ("MRR", ("A", "C", "D")),
                  ("dieu_toan_phan", ("A", "C", "D", "B+", "B bỏ nhãn", "A gắn nhãn", "C gắn nhãn", "D gắn nhãn")),
                  ("khoan_toan_phan", ("A gắn nhãn", "C gắn nhãn", "D gắn nhãn"))):
        for a in ds:
            so("110 câu", k, a, "B", S["B", k], S[a, k], q, loai, van_ban)

    # bộ 170 câu
    T = bs._diem([r for r in _doc(RA / "kiem_tra_sinh.jsonl") if r["bien"] in ("B·goc", "KS·N", "KS·P1N")]
                 + _doc(RA / "phan_bien_170.jsonl"))
    Q2 = {x["qid"]: x for x in bs._170()}
    loai, van_ban = {i: x["loai"] for i, x in Q2.items()}, {i: x["gold"][0]["doc_id"] for i, x in Q2.items()}
    for m, ds in (("dieu", ("A·goc", "B+·goc", "AH·goc", "DH·goc", "KS·P1N", "KS·N")), ("khoan", ("AH·goc", "DH·goc"))):
        for a in ds:
            so("170 câu", f"{m}_toan_phan", a, "B", T["B·goc", m], T[a, m], sorted(Q2), loai, van_ban)
    _ghi("ra_soat_cum.csv", dong)


def bo_boc() -> None:
    """Precision/recall/F1 gộp trên từng trích dẫn, 120 câu trả lời. Dòng người đọc chấm Đúng (bản bóc khớp hẳn) lấy tập
    người đọc = tập máy; dòng còn lại phân tích chuỗi người đọc ghi. nhan_25.txt là vòng chấm lại sau khi sửa bộ bóc."""
    nhan, _ = ap_nhan.doc_nhan(ch.GOC / "nhan_120.txt")
    nhan |= ap_nhan.doc_nhan(ch.GOC / "nhan_25.txt")[0]
    ct.nap_so_hieu_chunk(["A_s0", "B_s0"])
    chon, _, _ = pilot.chon_dong(ghi_giai_ma=False)
    muc = {"dieu": lambda t: t[:2], "khoan": lambda t: t[:3], "diem": lambda t: t}
    dem = {}
    for n, r in enumerate(chon, 1):
        thay, nh = nhan[f"{n:03d}"]
        may = set(trich_dan.boc(r["tra_loi"], mac_dinh=ct._SH_CHUNK.get((r.get("chunk_id") or [None])[0]),
                                cho_phep_khong_dieu=any(g.get("dieu") is None for g in r["gold"])))
        nguoi = may if nh == "Đúng" else ap_nhan.tap_nguoi_doc(thay)
        for m, f in muc.items():
            a, b = {f(t) for t in may}, {f(t) for t in nguoi}
            if m == "dieu" and a != b:
                print("lệch", f"{n:03d}", r["pp"], nh, thay, "| máy:", [pilot._nhan_trich(t) for t in may])
            for pp in (r["pp"], "Tổng"):
                dem.setdefault((m, pp), []).append((len(a & b), len(a - b), len(b - a)))
    dong, rng = [], random.Random(2026)

    def f1(ds):
        tp, fp, fn = (sum(x[i] for x in ds) for i in range(3))
        return tp, fp, fn, tp / (tp + fp), tp / (tp + fn), 2 * tp / (2 * tp + fp + fn)
    for (m, pp), ds in sorted(dem.items()):
        tp, fp, fn, p, rc, f = f1(ds)
        bt = sorted(f1([rng.choice(ds) for _ in ds])[5] for _ in range(2000))
        dong.append({"muc": m, "bien_the": pp, "so_cau": len(ds), "dung": tp, "thua": fp, "sot": fn,
                     "precision": round(p, 4), "recall": round(rc, 4), "f1": round(f, 4),
                     "f1_ci": f"[{bt[50]:.3f}; {bt[1949]:.3f}]"})
    _ghi("ra_soat_bo_boc.csv", dong)


def trung_dieu() -> None:
    from thuc_nghiem import kiem_tra_doc_lap as kt
    moi = kt._cau_hoi()
    cu = {"bộ chính": _doc(ch.GOC / "eval/questions.jsonl"),
          "bộ chunk con": _doc(ch.GOC / "eval/manh_con.draft.jsonl")}
    def khoa(ds):
        return {(g["doc_id"], g["dieu"], g.get("kem_theo")) for x in ds for g in x["gold"] if g.get("dieu") is not None}
    K, V = khoa(moi), {g["doc_id"] for x in moi for g in x["gold"]}
    print(f"bộ 170 câu: {len(moi)} câu, {len(K)} Điều, {len(V)} văn bản")
    cu["cả hai"] = cu["bộ chính"] + cu["bộ chunk con"]
    for ten, ds in cu.items():
        c = khoa(ds)
        cau = sum(bool(khoa([x]) & c) for x in moi)
        vb = {g["doc_id"] for x in ds for g in x["gold"]}
        print(f"  trùng với {ten} ({len(ds)} câu, {len(c)} Điều, {len(vb)} văn bản): {len(K & c)} Điều, {cau} câu, "
              f"{len(V & vb)} văn bản")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("buoc", choices=("cum", "bo_boc", "trung_dieu"))
    globals()[ap.parse_args().buoc]()
