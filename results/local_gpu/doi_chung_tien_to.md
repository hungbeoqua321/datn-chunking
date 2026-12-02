# Đối chứng tiền tố nhãn — A, A_H, A+, B−, B ở tầng truy hồi

Sinh bằng `python -m eval.doi_chung`, bộ chính 110 câu, 50 ứng viên, τ = 0,5, bootstrap ghép cặp 95% (1.000 lần, phân tầng theo nhóm câu hỏi); **đậm** = khoảng tin cậy chứa 0. **Chỉ tầng truy hồi** — ba chỉ mục đối chứng chưa có câu trả lời sinh ra nên tầng trích xuất của chúng vẫn **chưa đo**.

Năm cấu hình, khác nhau ở hai trục — ranh giới cắt và tiền tố nhãn:

| ký hiệu | chỉ mục | ranh giới | tiền tố |
|---|---|---|---|
| A | `A_s0` | cửa sổ cố định 300 từ | không |
| A_H | `A_H_s0` | cửa sổ cố định 300 từ | có, tiền tố phân cấp |
| A+ | `Acong_s0` | cửa sổ cố định 300 từ | có, `[Số hiệu] [Trích yếu]` |
| B− | `Btru_s0` | Điều → khoản → điểm | không |
| B | `B_s0` | Điều → khoản → điểm | có, tiền tố phân cấp |

Kiểm soát: A và B chấm lại ra đúng số đã có trong `results/local_gpu/metrics_truy_hoi.csv`; lệch là dừng và không ghi tệp nào.

## 1. Bộ chính

| pp | R@1 | R@5 | R@1200t | MRR |
|---|---:|---:|---:|---:|
| A | 0,3364 | 0,6909 | 0,6273 | 0,4862 |
| A_H | 0,3455 | 0,6909 | 0,6091 | 0,4997 |
| A+ | 0,3273 | 0,6727 | 0,6182 | 0,4809 |
| B− | 0,4545 | 0,7818 | 0,8000 | 0,5850 |
| B | 0,4455 | 0,7909 | 0,7818 | 0,5789 |

## 2. Tách hai trục — chỉ ở tầng truy hồi

Mỗi dòng đổi đúng một trục, trừ dòng cuối. **In đủ cả ba mốc ngân sách**: tiền tố chiếm ngân sách từ thật (`eval/cham.py` `so_tu_doc` đếm cả tiền tố) nhưng được cộng 0 độ phủ, nên ngân sách càng chặt thì cái giá của tiền tố càng lộ.

**R@5**

| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |
|---|---|---|---|---|
| A_H − A | thêm tiền tố phân cấp vào cửa sổ cố định | +0,0000 [-0,0545; +0,0545] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| A+ − A | thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định | -0,0182 [-0,0545; +0,0182] **(CI chứa 0)** | 0,6250 | 1,0000 ✗ |
| B− − A | đổi sang ranh giới Điều/khoản, **không** tiền tố | +0,0909 [+0,0182; +0,1636] | 0,0309 | 0,1235 ✗ |
| B − B− | thêm tiền tố vào chunk đã cắt theo cấu trúc | +0,0091 [-0,0182; +0,0455] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| B − A_H | đổi ranh giới, giữ nguyên việc có tiền tố | +0,1000 [+0,0273; +0,1727] | 0,0192 | 0,0961 ✗ |
| B − A | cả hai thay đổi cùng lúc | +0,1000 [+0,0364; +0,1636] | 0,0127 | 0,0764 ✗ |

**R@300t**

| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |
|---|---|---|---|---|
| A_H − A | thêm tiền tố phân cấp vào cửa sổ cố định | +0,0091 [-0,0545; +0,0727] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| A+ − A | thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định | -0,0091 [-0,0727; +0,0455] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| B− − A | đổi sang ranh giới Điều/khoản, **không** tiền tố | +0,1727 [+0,0818; +0,2545] | 0,0009 | 0,0053 ✓ |
| B − B− | thêm tiền tố vào chunk đã cắt theo cấu trúc | -0,0091 [-0,0727; +0,0455] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| B − A_H | đổi ranh giới, giữ nguyên việc có tiền tố | +0,1545 [+0,0727; +0,2364] | 0,0015 | 0,0076 ✓ |
| B − A | cả hai thay đổi cùng lúc | +0,1636 [+0,0727; +0,2455] | 0,0021 | 0,0084 ✓ |

**R@600t**

| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |
|---|---|---|---|---|
| A_H − A | thêm tiền tố phân cấp vào cửa sổ cố định | -0,1455 [-0,2182; -0,0636] | 0,0009 | 0,0026 ✓ |
| A+ − A | thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định | -0,1636 [-0,2455; -0,0909] | 0,0001 | 0,0005 ✓ |
| B− − A | đổi sang ranh giới Điều/khoản, **không** tiền tố | +0,2091 [+0,1182; +0,3000] | 0,0001 | 0,0003 ✓ |
| B − B− | thêm tiền tố vào chunk đã cắt theo cấu trúc | -0,0727 [-0,1364; -0,0091] | 0,0574 | 0,0574 ✗ |
| B − A_H | đổi ranh giới, giữ nguyên việc có tiền tố | +0,2818 [+0,2000; +0,3727] | 0,0000 | 0,0000 ✓ |
| B − A | cả hai thay đổi cùng lúc | +0,1364 [+0,0364; +0,2273] | 0,0167 | 0,0333 ✓ |

**R@1200t**

| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |
|---|---|---|---|---|
| A_H − A | thêm tiền tố phân cấp vào cửa sổ cố định | -0,0182 [-0,0727; +0,0364] **(CI chứa 0)** | 0,7539 | 1,0000 ✗ |
| A+ − A | thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định | -0,0091 [-0,0545; +0,0364] **(CI chứa 0)** | 1,0000 | 1,0000 ✗ |
| B− − A | đổi sang ranh giới Điều/khoản, **không** tiền tố | +0,1727 [+0,0909; +0,2545] | 0,0002 | 0,0009 ✓ |
| B − B− | thêm tiền tố vào chunk đã cắt theo cấu trúc | -0,0182 [-0,0636; +0,0182] **(CI chứa 0)** | 0,6875 | 1,0000 ✗ |
| B − A_H | đổi ranh giới, giữ nguyên việc có tiền tố | +0,1727 [+0,0909; +0,2545] | 0,0002 | 0,0009 ✓ |
| B − A | cả hai thay đổi cùng lúc | +0,1545 [+0,0818; +0,2273] | 0,0002 | 0,0009 ✓ |

**MRR**

| hiệu | đổi gì | giá trị | McNemar p | p sau Holm |
|---|---|---|---|---|
| A_H − A | thêm tiền tố phân cấp vào cửa sổ cố định | +0,0135 [-0,0248; +0,0529] **(CI chứa 0)** | — | — |
| A+ − A | thêm tiền tố số hiệu + trích yếu vào cửa sổ cố định | -0,0052 [-0,0394; +0,0289] **(CI chứa 0)** | — | — |
| B− − A | đổi sang ranh giới Điều/khoản, **không** tiền tố | +0,0988 [+0,0319; +0,1570] | — | — |
| B − B− | thêm tiền tố vào chunk đã cắt theo cấu trúc | -0,0061 [-0,0419; +0,0255] **(CI chứa 0)** | — | — |
| B − A_H | đổi ranh giới, giữ nguyên việc có tiền tố | +0,0792 [+0,0211; +0,1392] | — | — |
| B − A | cả hai thay đổi cùng lúc | +0,0927 [+0,0294; +0,1535] | — | — |

McNemar chính xác hai phía trên dãy nhị phân ghép cặp (`eval/cham.py:184`), hiệu chỉnh Holm–Bonferroni cho sáu phép so của cùng một độ đo (`eval/cham.py:196`); ✓ = còn đạt 0,05 sau hiệu chỉnh. MRR không nhị phân nên không chấm McNemar.


## 3. Theo tập con — R@5

| tập | n | A | A_H | A+ | B− | B |
|---|---:|---:|---:|---:|---:|---:|
| tất cả | 110 | 0,6909 | 0,6909 | 0,6727 | 0,7818 | 0,7909 |
| nhóm dan_chieu | 9 | 0,3333 | 0,3333 | 0,3333 | 0,3333 | 0,3333 |
| nhóm dieu_dai | 19 | 0,4737 | 0,5789 | 0,5263 | 0,6316 | 0,6316 |
| nhóm don_gian | 50 | 0,7600 | 0,7400 | 0,7000 | 0,9000 | 0,9000 |
| nhóm khong_co_dieu | 15 | 0,9333 | 0,9333 | 0,9333 | 0,9333 | 0,9333 |
| nhóm xuyen_khoan | 17 | 0,7059 | 0,6471 | 0,7059 | 0,7059 | 0,7647 |
| gold trung lập | 34 | 0,7647 | 0,8529 | 0,7941 | 0,8529 | 0,8824 |
| gold trùng ranh giới | 76 | 0,6579 | 0,6184 | 0,6184 | 0,7500 | 0,7500 |

Số liệu thô: `results/local_gpu/doi_chung_tien_to.csv`; điểm từng câu: `results/local_gpu/doi_chung_tien_to.jsonl`. Tổng thời gian 27s.
