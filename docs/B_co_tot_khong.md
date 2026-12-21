# B có tốt không, tốt nhờ đâu, và với điều dài thì sao

Ba câu hỏi, trả lời bằng số đã có trong repo. Bộ số dùng ở đây là bộ chính của quyển,
`results/local_gpu/` [results/bao_cao_so_sanh.md]. Mỗi số kèm tên tệp nguồn trong ngoặc vuông.
Hiệu số dùng bootstrap ghép cặp 95%, 1.000 lần, phân tầng theo nhóm câu hỏi [results/bao_cao_so_sanh.md];
hiệu số có khoảng tin cậy chứa 0 được đánh dấu **(CI chứa 0)** và không được coi là có ý nghĩa
thống kê.

Một phép đo **được chạy mới** cho tài liệu này: ba chỉ mục đối chứng `A_H_s0`, `Acong_s0`,
`Btru_s0` đã dựng và nhúng từ lâu nhưng chưa từng được chấm, nay được chấm ở tầng truy hồi bằng
`python -m eval.doi_chung` (27 giây, không gọi mô hình sinh) → [results/local_gpu/doi_chung_tien_to.md].
Mọi số khác đều đọc ra từ tệp kết quả đã có.

Ký hiệu: **A** cửa sổ cố định 300 từ; **C** gom câu nguyên tới 300 từ; **D** phân chia ngữ nghĩa;
**B** phân chia theo Điều → khoản → điểm, mỗi chunk mang tiền tố đường dẫn; **E** là B cộng ba
thành phần bù ngữ cảnh; **B+**, **E2**, **E3** mở rộng khối truy hồi lên cả Điều cha
[results/bao_cao_so_sanh.md].

---

## 3a. B có thật sự tốt không?

### Trên cả 110 câu

| pp | R@5 | MRR | trích xuất khớp hoàn toàn | đủ gold |
|---|---:|---:|---:|---:|
| A | 0,6909 | 0,4862 | 0,2091 | 0,2545 |
| C | 0,7545 | 0,5641 | 0,1727 | 0,2182 |
| D | 0,7091 | 0,5496 | 0,1909 | 0,2273 |
| **B** | **0,7909** | **0,5789** | **0,5364** | **0,6455** |

*Nguồn: [results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv].*

| hiệu | R@5 | MRR | khớp hoàn toàn | đủ gold |
|---|---|---|---|---|
| B − A | +0,1000 [+0,0273; +0,1636] | +0,0927 [+0,0290; +0,1515] | +0,3273 [+0,2364; +0,4091] | +0,3909 [+0,3000; +0,4727] |
| B − C | +0,0364 [−0,0273; +0,1000] **(CI chứa 0)** | +0,0148 [−0,0497; +0,0839] **(CI chứa 0)** | +0,3636 [+0,2636; +0,4545] | +0,4273 [+0,3273; +0,5182] |
| B − D | +0,0818 [+0,0091; +0,1545] | +0,0293 [−0,0362; +0,0990] **(CI chứa 0)** | +0,3455 [+0,2545; +0,4273] | +0,4182 [+0,3364; +0,5000] |

*Nguồn: [results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv]. Bộ local ghi hiệu theo
chiều `C − B` và `D − B`; hai dòng dưới đã đổi dấu.*

Đọc bảng: khoảng cách lớn nằm ở tầng trích xuất, không nằm ở tầng truy hồi. Ở trích xuất khớp hoàn
toàn, B hơn cả ba đường cơ sở từ +0,3273 đến +0,3636, mọi khoảng tin cậy đều không chứa 0. Ở truy
hồi, B hơn A và D một lượng nhỏ, còn **B không hơn C một cách đo được**: R@5 +0,0364 và MRR +0,0148
đều có khoảng tin cậy chứa 0. Cách gom câu C truy hồi gần ngang B nhưng trích xuất kém hơn B
+0,3636.

### Gold dựng theo Điều thì B thắng là đương nhiên?

Nghi vấn này được tách riêng bằng hai tập con: **34 câu gold trung lập** — khoảng gold không trùng
ranh giới chunk nào của B — và **76 câu gold trùng ranh giới** [results/local_gpu/metrics_truy_hoi.csv].

**34 câu gold trung lập**

| pp | R@5 | MRR | khớp hoàn toàn | đủ gold |
|---|---:|---:|---:|---:|
| A | 0,7647 | 0,5877 | 0,2059 | 0,2059 |
| C | 0,9412 | 0,7083 | 0,2353 | 0,2353 |
| D | 0,8235 | 0,6584 | 0,2059 | 0,2059 |
| **B** | **0,8824** | **0,7583** | **0,6471** | **0,7059** |

| hiệu | R@5 | MRR | khớp hoàn toàn | đủ gold |
|---|---|---|---|---|
| B − A | +0,1176 [+0,0000; +0,2353] **(CI chứa 0)** | +0,1707 [+0,0525; +0,2826] | +0,4412 [+0,3235; +0,5588] | +0,5000 [+0,3824; +0,6176] |

**76 câu gold trùng ranh giới**

| pp | R@5 | MRR | khớp hoàn toàn | đủ gold |
|---|---:|---:|---:|---:|
| A | 0,6579 | 0,4408 | 0,2105 | 0,2763 |
| C | 0,6711 | 0,4995 | 0,1447 | 0,2105 |
| D | 0,6579 | 0,5009 | 0,1842 | 0,2368 |
| **B** | **0,7500** | **0,4986** | **0,4868** | **0,6184** |

| hiệu | R@5 | MRR | khớp hoàn toàn | đủ gold |
|---|---|---|---|---|
| B − A | +0,0921 [+0,0132; +0,1711] | +0,0578 [−0,0118; +0,1271] **(CI chứa 0)** | +0,2763 [+0,1842; +0,3816] | +0,3421 [+0,2368; +0,4474] |

*Nguồn: [results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv].*

Đọc bảng: lợi thế trích xuất của B **không biến mất** khi bỏ lợi thế ranh giới — trên tập trung lập
nó còn **lớn hơn** trên tập trùng ranh giới (+0,4412 so với +0,2763). Đây là bằng chứng chính chống
lại nghi vấn "gold thiên vị B". Mặt khác, trên tập trung lập thì **truy hồi của B không hơn A một
cách đo được** (R@5 +0,1176, khoảng tin cậy chạm 0), và **C truy hồi tốt nhất trong cả bốn** với
R@5 0,9412. Nói cách khác: không thấy dấu hiệu ranh giới gold giúp B ở tầng truy hồi (B hơn A +0,118 trên gold trung lập, +0,092 trên
gold trùng ranh giới), và lợi thế ở tầng trích xuất cũng không giảm trên gold trung lập.

### Theo seed

A dịch cửa sổ theo bốn seed; B không có seed nên phép so dùng E, vốn dựng trên B
[results/bao_cao_so_sanh.md]. Trích xuất khớp hoàn toàn, E trừ A, tính lại từ
[results/local_gpu/thu_them/chi_tiet_cau.jsonl]:

| seed của A | A | E | E − A |
|---|---:|---:|---|
| 0 | 0,2091 | 0,5636 | +0,3545 [+0,2636; +0,4364] |
| 1 | 0,2364 | 0,5636 | +0,3273 [+0,2364; +0,4091] |
| 2 | 0,2273 | 0,5636 | +0,3364 [+0,2364; +0,4182] |
| 3 | 0,2455 | 0,5636 | +0,3182 [+0,2273; +0,4000] |

Cả bốn khoảng tin cậy đều không chứa 0. A dao động theo seed với độ lệch chuẩn 0,016 và 37/110 câu
đổi kết quả; E không đổi câu nào (0/110) [results/bao_cao_so_sanh.md]. Kết luận không phải là tác dụng của
một lần cắt may mắn.

### Tái lập

| phép so | kết quả |
|---|---|
| Cài sạch vào thư mục trống theo README | B đạt R@5 0,791, R@1200 từ 0,782, MRR 0,579 — trùng đúng bộ local và bộ VPS [results/local_gpu/kiem_cai_sach.md] |
| Cài sạch so bộ local | 280/280 điểm chung trùng tuyệt đối, 225/225 hiệu số trùng; cận khoảng tin cậy lệch tối đa 0,020 do hai đoạn mã rút mẫu khác thứ tự [results/local_gpu/kiem_cai_sach.md] |
| Cài sạch so bộ VPS | 448/448 điểm chung, B 64/64 trùng; lệch 9 giá trị, đều của D; vì sao bảng VPS lệch thì chưa xác định [results/local_gpu/kiem_cai_sach.md] |
| Dựng lại toàn bộ trên GPU, so bảng truy hồi với VPS | 925/952 dòng trùng tuyệt đối; 27 dòng lệch đều dính D, quy về đúng 1 câu/110, do hoà điểm tuyệt đối giữa hai chunk cùng nội dung [results/local_gpu/buoc0.md] |
| Vân chunk so với VPS | 20/20 tệp trùng tuyệt đối [results/local_gpu/buoc0.md] |
| Sinh câu trả lời | **không** trùng VPS từng chữ: cùng 10 câu, ngữ cảnh trùng 10/10 nhưng câu trả lời trùng từng ký tự 6/10; trên GPU thì sinh là tất định, chạy lại trùng 10/10 [results/local_gpu/buoc0.md] |

Tái lập được ở tầng chunk và tầng truy hồi. Tầng trích xuất **không so từng câu được** giữa hai máy,
chỉ so được theo phân phối [results/local_gpu/buoc0.md].

### Kết luận 3a

B hơn cả ba đường cơ sở ở trích xuất một cách có ý nghĩa thống kê, +0,3273 so với A, +0,3636 so với
C, +0,3455 so với D [results/local_gpu/metrics_trich_dan.csv], và kết luận này đứng vững trên 34 câu gold
trung lập với +0,4412 [results/local_gpu/metrics_trich_dan.csv]. Ở truy hồi, B hơn A +0,1000 và hơn D
+0,0818, nhưng **chưa hơn C một cách đo được** (+0,0364, CI chứa 0)
[results/local_gpu/metrics_truy_hoi.csv]. B thua ở hai chỗ: nhóm `dan_chieu` 9 câu, A 0,333 so với B 0,111
[results/bao_cao_so_sanh.md], và MRR của nhóm `xuyen_khoan`, A 0,577 so với B 0,417 [results/bao_cao_so_sanh.md].

---

## 3b. Điều gì khiến B tốt?

### Hai nguồn lợi thế, tách bằng ba chỉ mục đối chứng

B khác A ở **hai** thứ cùng lúc: ranh giới cắt bám Điều/khoản/điểm, và tiền tố nhãn
`[số hiệu] … > Điều N > Khoản k` gắn vào mỗi chunk. Thiết kế có sẵn ba chỉ mục đối chứng để tách hai
trục đó ra [docs/do-an.md]. Ba chỉ mục này đã dựng chunk và đã nhúng từ lâu nhưng **chưa từng được
chấm**; chúng được chấm lần đầu ngày 27/11 bằng `python -m eval.doi_chung`, chỉ ở tầng truy hồi.

| ký hiệu | chỉ mục | ranh giới | tiền tố |
|---|---|---|---|
| A | `A_s0` | cửa sổ cố định 300 từ | không |
| A_H | `A_H_s0` | cửa sổ cố định 300 từ | có, tiền tố phân cấp |
| A+ | `Acong_s0` | cửa sổ cố định 300 từ | có, `[Số hiệu] [Trích yếu]` |
| B− | `Btru_s0` | Điều → khoản → điểm | không |
| B | `B_s0` | Điều → khoản → điểm | có, tiền tố phân cấp |

| pp | R@1 | R@5 | R@1200t | MRR |
|---|---:|---:|---:|---:|
| A | 0,3364 | 0,6909 | 0,6273 | 0,4862 |
| A_H | 0,3455 | 0,6909 | 0,6091 | 0,4997 |
| A+ | 0,3273 | 0,6727 | 0,6182 | 0,4809 |
| B− | 0,4545 | 0,7818 | **0,8000** | **0,5850** |
| B | 0,4455 | **0,7909** | 0,7818 | 0,5789 |

*Nguồn: [results/local_gpu/doi_chung_tien_to.csv]. Kiểm soát: A và B chấm lại ra đúng số đã có trong
[results/local_gpu/metrics_truy_hoi.csv]; lệch là script dừng và không ghi gì.*

Mỗi dòng đổi **đúng một trục**, trừ dòng cuối. Cột p là McNemar chính xác hai phía, cột Holm là p
sau hiệu chỉnh Holm–Bonferroni cho sáu phép so của cùng một độ đo; ✓ nghĩa là còn đạt 0,05 sau hiệu
chỉnh [results/local_gpu/doi_chung_tien_to.md].

| hiệu | R@5 (Holm) | R@600t (Holm) | R@1200t (Holm) |
|---|---|---|---|
| A_H − A | +0,0000 [−0,0545; +0,0545] (1,000 ✗) | **−0,1455 [−0,2182; −0,0636]** (0,0026 ✓) | −0,0182 [−0,0727; +0,0364] (1,000 ✗) |
| A+ − A | −0,0182 [−0,0545; +0,0182] (1,000 ✗) | **−0,1636 [−0,2455; −0,0909]** (0,0005 ✓) | −0,0091 [−0,0545; +0,0364] (1,000 ✗) |
| **B− − A** | +0,0909 [+0,0182; +0,1636] (0,1235 ✗) | **+0,2091 [+0,1182; +0,3000]** (0,0003 ✓) | **+0,1727 [+0,0909; +0,2545]** (0,0009 ✓) |
| B − B− | +0,0091 [−0,0182; +0,0455] (1,000 ✗) | −0,0727 [−0,1364; −0,0091] (0,0574 ✗) | −0,0182 [−0,0636; +0,0182] (1,000 ✗) |
| B − A | +0,1000 [+0,0364; +0,1636] (0,0764 ✗) | **+0,1364 [+0,0364; +0,2273]** (0,0333 ✓) | **+0,1545 [+0,0818; +0,2273]** (0,0009 ✓) |

*Nguồn: [results/local_gpu/doi_chung_tien_to.md]. Bảng đầy đủ năm độ đo nằm trong tệp đó.*

**Ranh giới là trục duy nhất có lợi thế sống qua hiệu chỉnh đa so sánh.** B− − A đạt +0,2091 ở
R@600t và +0,1727 ở R@1200t, cả hai còn ✓ sau Holm. Riêng ở **R@5 thì không hiệu số nào sống sót**:
p nhỏ nhất là 0,0127 của B − A, nhân 6 thành 0,0764. Vì vậy luận điểm ranh giới phải dựa vào các độ
đo ngân sách từ, **không dựa vào R@5**.

**Không được nói "ranh giới làm gần như toàn bộ".** Tỉ số +0,0909 / +0,1000 = 0,91 là tỉ số của hai
ước lượng đều nhiễu. Bootstrap chính tỉ số đó ra khoảng tin cậy [0,50; 1,27] ở R@5 — số liệu vẫn
tương thích với việc ranh giới chỉ đóng góp một nửa.

**Tiền tố: chưa đo được ở R@5, nhưng có hại rõ ở ngân sách chặt.** B − B− ở R@5 là +0,0091, đúng
**một câu trên 110**, phân ly chỉ 3 câu và McNemar p = 1,000. Với độ lệch chuẩn hiệu ghép cặp
0,166, bộ 110 câu chỉ đủ công suất 80% để phát hiện hiệu từ khoảng 0,044 trở lên — gấp năm lần cái
quan sát được. Kết luận đúng là **chưa đo được**, không phải "không có tác dụng": cận trên +0,0455
vẫn tương thích với việc tiền tố đóng góp tới 45% lợi thế.

Ở **R@600t** thì tiền tố lộ mặt: thêm tiền tố vào cửa sổ cố định làm **mất** −0,1455 (A_H) và
−0,1636 (A+), cả hai ✓ sau Holm. Cơ chế có sẵn trong repo: tiền tố trung bình 36 từ ở A_H, 38 từ ở
B, 16 từ ở A+, 0 từ ở A và B− [results/buoc3/thong_ke_chunk.md]. Ngân sách đếm cả tiền tố
(`eval/cham.py` `so_tu_doc`) nhưng độ phủ chỉ chấm phần nội dung, nên ở 600 từ cái giá của tiền tố
lộ ra. Phải nói rõ: phép so này **một phần mang tính cơ học**, không thuần tuý là chất lượng truy
hồi.

**A_H − A = 0,0000 là triệt tiêu, không phải vắng mặt.** 10 trong 110 câu đổi kết cục, 5 lên 5
xuống. Theo tập con: nhóm `dieu_dai` +0,1053, gold trung lập +0,0882, còn `xuyen_khoan` −0,0588 và
gold trùng ranh giới −0,0395 [results/local_gpu/doi_chung_tien_to.md]. Tiền tố giúp đúng chỗ gold
không nằm gọn trong một chunk và làm nhiễu ở chỗ gold đã nằm gọn.

**Và trên chính tập gold trung lập, tiền tố đi xa đúng bằng ranh giới.** A_H đạt R@5 0,8529, B−
cũng 0,8529, hai hiệu so với A đều là +0,0882 [results/local_gpu/doi_chung_tien_to.md]. Đây là tập
mà ba căn cứ ở tầng trích xuất dựa vào, nên trên tập đó không thể nói ranh giới làm hết việc.

**Kết quả này xác nhận giả thuyết cũ, không bác bỏ nó.** Cơ chế đề xuất cho tiền tố là mô hình
**chép nhãn** từ tiền tố vào câu trích dẫn — một cơ chế ở tầng sinh, không hứa hẹn gì ở tầng nhúng.
Việc tiền tố không giúp truy hồi chính là điều giả thuyết đó dự đoán. Phần phải sửa là **phạm vi
câu chữ**: lợi thế truy hồi +0,1000 chỉ bằng khoảng một phần ba khoảng cách trích xuất +0,3273, nên
"nguồn lợi thế của B" ở tầng truy hồi và ở tầng trích xuất là hai câu hỏi khác nhau, phải trả lời
riêng.

### Tầng trích xuất: đã đo cho A_H và B−, chưa đo A+

A_H và B− đã được sinh và chấm trên 110 câu, mức Điều: A gắn nhãn 0,445, B bỏ nhãn 0,255, so với A 0,209
và B 0,536 [thuc_nghiem/ket_qua/phan_bien_nhan.csv]. Phần lớn lợi thế trích xuất đi theo nhãn; phần của
ranh giới nhỏ hơn và chưa chắc chắn (B hơn A gắn nhãn 0,091, McNemar p = 0,076). A+ vẫn chưa đo.

Phần nói được bằng số đã có, ở tầng trích xuất:

**Thứ nhất, khoảng cách dồn ở tầng trích xuất.** Gold vào được ngữ cảnh ở 0,627 số câu với A và
0,782 với B, hơn nhau +0,155; trích xuất hơn nhau +0,327, gấp đôi [results/bao_cao_so_sanh.md]. Nếu lợi thế
chỉ đến từ việc cắt đúng chỗ thì hai con số phải xấp xỉ nhau. Chênh lệch gấp đôi cho thấy phần lớn
lợi thế sinh ra **sau** khi đã lấy đúng đoạn.

**Thứ hai, số Điều mô hình tự đoán.** Đây là số Điều được trích mà chuỗi "Điều N" không hề có trong
ngữ cảnh của đúng văn bản đó [results/bao_cao_so_sanh.md]:

| pp | Điều tự đoán / Điều được trích |
|---|---|
| A | 47/115 |
| C | 59/127 |
| D | 58/114 |
| **B** | **17/126** |

*Nguồn: [results/bao_cao_so_sanh.md].*

A, C và D đều không gắn nhãn Điều vào chunk, và cả ba đều có tỉ lệ tự đoán cao. B gắn nhãn, và tỉ lệ
tụt xuống 17/126. Đây là dấu vân tay của cơ chế tiền tố, không phải của ranh giới.

**Thứ ba, tập gold trung lập.** Trên 34 câu mà gold cố ý không trùng ranh giới của B, lợi thế trích
xuất của B **còn lớn hơn**: +0,4412 so với +0,2763 trên tập trùng ranh giới
[results/local_gpu/metrics_trich_dan.csv]. Phần lợi thế do ranh giới bị loại khỏi tập này, mà khoảng cách
không giảm.

### Cơ chế ở tầng sinh, kèm ví dụ

Mô hình **chép nhãn** từ tiền tố chunk vào câu trích dẫn. Chunk của A là một cửa sổ cắt giữa chừng,
thường không chứa chữ "Điều" nào, nên mô hình phải suy số Điều từ nội dung và suy sai.

**q120, nhóm `dieu_dai`** — hỏi giấy chứng nhận an toàn kỹ thuật cấp trước luật mới còn dùng được
đến khi nào; gold là 36/2024/QH15 Điều 89 khoản 6 [results/bao_cao_so_sanh.md]. Chunk đầu của A mở bằng
*"ngày Luật này có hiệu lực thi hành hoặc đang được đào tạo lái xe…"*, không có nhãn Điều; A trả lời
đúng nội dung nhưng trích **"Điều 6 của 36/2024/QH15"**, tức lấy số khoản làm số Điều. Chunk đầu của
B là `… > Điều 89. Quy định chuyển tiếp > Khoản 6`; B trả lời cùng nội dung và trích đúng
**"Điều 89 khoản 6"** [results/bao_cao_so_sanh.md].

**q058, nhóm `xuyen_khoan`** — hỏi mức phạt vi phạm phòng cháy chữa cháy ở hai tình huống; gold là
100/2015/QH13 Điều 313 khoản 1 và khoản 5 [results/bao_cao_so_sanh.md]. Ngữ cảnh của A là hai cửa sổ nằm
giữa Điều 313, chỉ toàn danh sách điểm, không nhãn; A trích sang bộ luật cũ,
**"Điều 240 khoản 1/khoản 4 của 15/1999/QH10"**. Chunk đầu của B là
`… > Điều 313. Tội vi phạm quy định về phòng cháy, chữa cháy > Khoản 5`; B trích đúng Điều 313
[results/bao_cao_so_sanh.md].

### Kết luận 3b

**Hai tầng, hai nguyên nhân khác nhau.**

Ở **tầng truy hồi**, trục đo được là **ranh giới**: B− − A = +0,2091 [+0,1182; +0,3000] ở R@600t và
+0,1727 [+0,0909; +0,2545] ở R@1200t, cả hai còn đạt 0,05 sau hiệu chỉnh Holm
[results/local_gpu/doi_chung_tien_to.md]. Tác dụng của tiền tố thì **chưa đo được**: B − B− ở R@5
là +0,0091, đúng một câu trên 110, McNemar p = 1,000; bộ 110 câu chỉ đủ công suất phát hiện hiệu từ
khoảng 0,044 trở lên. Ở ngân sách chặt 600 từ, tiền tố **có hại đo được** trên cửa sổ cố định:
−0,1455 (A_H) và −0,1636 (A+), đều ✓ sau Holm — phần nào vì ngân sách đếm cả tiền tố mà độ phủ
không tính cho nó.

Ở **tầng trích xuất**, bằng chứng chỉ về phía tiền tố: khoảng cách B − A là +0,3273, gấp đôi khoảng
cách gold vào ngữ cảnh +0,155; số Điều mô hình tự đoán giảm từ 47/115 ở A xuống 17/126 ở B; và lợi
thế giữ nguyên trên 34 câu gold trung lập, +0,4412 [results/bao_cao_so_sanh.md],
[results/local_gpu/metrics_trich_dan.csv].

Gộp lại: **ranh giới lo việc lấy đúng đoạn, tiền tố lo việc gọi đúng tên đoạn đó.** Hai tầng trả lời
hai câu hỏi khác nhau, không được gộp thành một câu. Và cơ chế của tiền tố — mô hình chép nhãn vào
câu trích dẫn — vốn không hứa hẹn gì ở tầng nhúng, nên kết quả truy hồi này **xác nhận** giả thuyết
cũ chứ không bác bỏ nó.

Hai chỗ còn thiếu. Thứ nhất, tầng trích xuất của A+ **chưa đo**; A_H và B− thì đã đo
(0,445 và 0,255, so với A 0,209 và B 0,536) [thuc_nghiem/ket_qua/phan_bien_nhan.csv]. Thứ hai, ngay ở
tầng truy hồi, **tỉ lệ** giữa hai trục chưa chốt được — bootstrap tỉ số ra [0,50; 1,27] ở R@5, và
trên 34 câu gold trung lập thì tiền tố đi xa đúng bằng ranh giới (A_H = B− = 0,8529).

---

## 3c. Với điều dài thì sao?

### Nhóm `dieu_dai`, 19 câu

| pp | R@5 | MRR | khớp hoàn toàn | đủ gold | hiệu khớp hoàn toàn so với B |
|---|---:|---:|---:|---:|---|
| A | 0,4737 | 0,3178 | 0,0000 | 0,0000 | −0,7368 [−0,8947; −0,5263] |
| C | 0,5789 | 0,3900 | 0,0526 | 0,0526 | −0,6842 [−0,8947; −0,4211] |
| D | 0,4211 | 0,3484 | 0,0000 | 0,0000 | −0,7368 [−0,8947; −0,5263] |
| **B** | **0,6316** | **0,5014** | **0,7368** | **0,7895** | — |
| B+ | 0,6316 | 0,5014 | 0,3158 | 0,3158 | −0,4211 [−0,6842; −0,1053] |
| E | 0,5789 | 0,4820 | 0,6842 | 0,7895 | −0,0526 [−0,1579; +0,0000] **(CI chứa 0)** |
| E2 | 0,6316 | 0,5014 | 0,3158 | 0,3158 | −0,4211 [−0,6842; −0,1053] |
| E3 | 0,6316 | 0,5014 | 0,3158 | 0,3158 | −0,4211 [−0,6842; −0,1053] |
| E2n | — | — | 0,6842 | — | xem dưới |

*Nguồn: [results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv]; riêng E2n từ
[results/local_gpu/thu_them/chi_tiet_cau.jsonl].*

Đọc bảng. Thứ nhất, đây là nhóm B thắng A đậm nhất trong cả đồ án: **0,7368 so với 0,0000** — A
không trích đúng một câu nào trong 19 câu. Thứ hai, truy hồi gần như không phân biệt được các phương
pháp: R@5 của B, B+, E2, E3 đều là 0,6316, còn A là 0,4737. Toàn bộ khoảng cách nằm ở trích xuất.

**Vì sao B+, E2, E3 tụt.** Cả ba đều mở rộng khối truy hồi lên cả Điều cha, và cả ba rơi từ 0,7368
xuống đúng 0,3158. Nguyên nhân là cách trình bày khối: nhãn "Điều N" chỉ đứng ở **đầu** khối đã mở
rộng, nên mô hình gán khoản sang Điều khác [results/bao_cao_so_sanh.md]. Trong 10 câu "B đúng, E2 dẫn sai"
có 9 câu là dẫn nhầm Điều; ví dụ q039 gold Điều 46 khoản 3, E2 trích "Điều 3 khoản 3"
[results/bao_cao_so_sanh.md].

**E2n cứu được bao nhiêu.** E2n gắn lại nhãn "(Điều N khoản k)" cho từng khoản bên trong khối mở
rộng. Trên nhóm `dieu_dai`, E2n đưa 0,3158 lên **0,6842** [results/local_gpu/thu_them/chi_tiet_cau.jsonl],
tức lấy lại gần hết phần đã mất, cứu 8/10 câu "B đúng, E2 dẫn sai" [results/bao_cao_so_sanh.md]. Trên cả 110
câu, E2n − E2 = +0,073 [+0,009; +0,136] nhưng vẫn chưa hơn B: −0,027 [−0,091; +0,045], chưa có ý
nghĩa thống kê [results/bao_cao_so_sanh.md].

### Đơn vị dài quá 350 từ

Cấu trúc Điều–khoản–điểm đã tự chia nhỏ văn bản tới mức chỉ còn **58.791 / 1.540.178 = 3,8%** số từ
nằm trong đơn vị phải cắt mù [results/phuong_phap_E_bu_ngu_canh.md]. Tầng cuối của E thay cửa sổ cố định
bằng cắt ngữ nghĩa có chặn trong phạm vi khoản, áp dụng cho **107 đơn vị**
[results/phuong_phap_E_bu_ngu_canh.md]; trong bộ câu hỏi có **21 câu** mà gold nằm trong 107 đơn vị đó
[results/phuong_phap_E_bu_ngu_canh.md].

### 21 câu tầng cuối của bộ manh_con

| pp | MRR | khớp hoàn toàn | hiệu MRR so với B |
|---|---:|---:|---|
| B | 0,3790 | 0,2381 | — |
| E (Eduoi) | 0,5048 | 0,3333 | +0,1258 [−0,0448; +0,2698] **(CI chứa 0)** |
| Etat_s — tắt tầng cuối ngữ nghĩa | 0,4167 | 0,1429 | +0,0377 [−0,0159; +0,1151] **(CI chứa 0)** |
| Echi_s — chỉ giữ tầng cuối ngữ nghĩa | 0,4742 | 0,3333 | +0,0952 [−0,0575; +0,2440] **(CI chứa 0)** |

*Nguồn: [results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv].*

Ba hiệu số đều có khoảng tin cậy chứa 0, nên **trên 21 câu này chưa cấu hình nào hơn B một cách đo
được**. Thứ tự giá trị điểm vẫn có ý nghĩa gợi ý: bỏ tầng cuối ngữ nghĩa (Etat_s) làm trích xuất rơi
xuống 0,1429, thấp hơn cả B; giữ tầng cuối ngữ nghĩa (Echi_s) giữ được 0,3333. Trên bộ manh_con 35
câu, tắt tầng cuối ngữ nghĩa là thay đổi **duy nhất** làm E xấu đi có ý nghĩa: −0,114 [−0,229;
−0,029] [results/bao_cao_so_sanh.md].

### Thí nghiệm độ dài chunk

Thí nghiệm này nằm ngoài thiết kế gốc, chạy trên 110 câu chính bằng chính hàm chấm của
`eval/chay_truy_hoi.py` [thuc_nghiem/ket_qua/metrics.md]. Chỉ có số **truy hồi**; trích xuất cho các
cấu hình này: chưa đo.

R@5, cột không rerank [thuc_nghiem/ket_qua/metrics.md]:

| N | A | B |
|---|---:|---:|
| 100 | 0,645 | 0,673 |
| 200 | 0,691 | 0,727 |
| 300 | 0,691 | 0,764 |
| 500 | 0,600 | 0,782 |
| B gốc (ngưỡng 350) | — | 0,791 |

Hai điều đọc được. Thứ nhất, **B tốt hơn A ở mọi giới hạn N**, và khoảng cách nới rộng khi N tăng:
+0,028 ở N=100, +0,182 ở N=500. Thứ hai, A có đỉnh ở N=200–300 rồi tụt khi N=500 (0,600), còn B thì
đơn điệu tăng theo N (0,673 → 0,782) và B gốc với ngưỡng 350 cho số cao nhất, 0,791. Cắt theo cấu
trúc chịu được chunk dài hơn vì ranh giới vẫn là ranh giới pháp lý.

Rerank nâng cả hai nhưng nâng A nhiều hơn: A300 từ 0,691 lên 0,855 với bge, trong khi B300 từ 0,764
lên 0,809 [thuc_nghiem/ket_qua/metrics.md]. Ở R@1200 từ, A500 không rerank chỉ đạt 0,500 trong khi
B500 đạt 0,782 [thuc_nghiem/ket_qua/metrics.md].

### Kết luận 3c

Điều dài là chỗ B thắng A lớn nhất ở trích xuất: **0,7368 so với 0,0000**, hiệu −0,7368 [−0,8947;
−0,5263] theo chiều A − B [results/local_gpu/metrics_trich_dan.csv]. Nhưng cũng chính nhóm này là chỗ việc
mở rộng lên Điều cha gây hại nặng nhất: B+, E2 và E3 đều rơi về 0,3158, mất −0,4211 [−0,6842;
−0,1053] [results/local_gpu/metrics_trich_dan.csv].

**Khuyến nghị cho điều dài.** Giữ B làm mặc định. Nếu cần mở rộng ngữ cảnh lên Điều cha thì **bắt
buộc gắn lại nhãn khoản bên trong khối**, theo đúng cách E2n làm: riêng nhóm `dieu_dai` cách này đưa
0,3158 lên 0,6842 [results/local_gpu/thu_them/chi_tiet_cau.jsonl]. Không gắn lại nhãn thì đừng mở rộng, vì
mở rộng trần làm mất hơn một nửa số câu đúng mà không đổi được gì ở truy hồi — R@5 của B và B+ đều
là 0,6316 [results/local_gpu/metrics_truy_hoi.csv].

---

## Phương pháp: vì sao đo như thế, bằng công thức gì

### Vì sao so sánh theo cách này

**Một biến đổi, mọi thứ khác ghim.** Giữa các nhánh chỉ có cách phân chia văn bản thay đổi; mô hình
nhúng, cách truy hồi, k, mô hình sinh và prompt giữ nguyên [docs/do-an.md]. Nếu đổi đồng thời hai
thứ thì không quy được chênh lệch về đâu.

**Đo tách hai tầng.** Truy hồi và trích xuất được báo riêng, vì cơ chế có thể nằm ở tầng nào cũng
được. Quyết định này hoá ra là quyết định quan trọng nhất của đồ án: câu trả lời **khác nhau** giữa
hai tầng. B hơn A +0,1000 ở Recall@5 nhưng +0,3273 ở trích xuất
[results/local_gpu/metrics_truy_hoi.csv], [results/local_gpu/metrics_trich_dan.csv]. Gộp hai tầng
làm một chỉ số thì mất hẳn phát hiện này.

**Kiểm soát chạy cùng lượt.** Mỗi thử nghiệm thêm có một cấu hình kiểm soát là cấu hình gốc chạy lại
trong cùng lượt, cùng server — không lấy số bước trước ra so. 14 biến kiểm soát × 110 câu trùng từng
ký tự với bước 1 [results/bao_cao_so_sanh.md]. Lý do: nhịp sinh, thứ tự nạp và trạng thái server đều
có thể đổi kết quả ở token sát nút.

**Gold trung lập có từ trước, không dựng sau khi thấy kết quả.** Tập 34 câu mà gold cố ý không trùng
ranh giới chunk nào của B tồn tại để phản bác nghi vấn "gold thiên vị B"
[results/bao_cao_so_sanh.md]. Dựng sau khi đã biết kết quả thì mất giá trị phản biện.

### Công thức

Mọi định nghĩa dưới đây nằm trong `eval/cham.py`.

**Độ phủ của một đơn vị gold.** Với đơn vị gold *g* = [start, end) trong một văn bản, và tập chunk
*C* lấy được:

> cov(*g*, *C*) = (số ký tự của [start, end) nằm trong hợp các khoảng của *C* cùng văn bản) / (end − start)

Hợp các khoảng được tính có gộp chồng lấn, nên một ký tự không bị đếm hai lần. Nếu gold có bản tương
đương ở văn bản khác — ví dụ bản hợp nhất cùng Điều, cùng khoản, nguyên văn giống hệt — thì lấy
**max** độ phủ trên gold và mọi bản tương đương.

**Ngưỡng đạt.** τ = 0,5. Một đơn vị gold coi là lấy được khi cov ≥ τ.

**Recall@k.** Gold có thể gồm nhiều đơn vị. Recall@k = 1 khi **mọi** đơn vị gold đều đạt τ trong
top-k, 0 nếu không. Đây là quy ước "đủ cả", không phải trung bình từng đơn vị — câu cần hai Điều mà
chỉ lấy được một thì tính là trượt.

**MRR.** 1/r*, với r* là hạng nhỏ nhất mà top-r đã đạt "đủ cả"; bằng 0 nếu không đạt trong top-k
(k = 10).

**Recall@W — ngân sách từ.** Lấy **chunk nguyên** theo thứ hạng cho tới khi chunk kế tiếp làm vượt
ngân sách thì dừng; chunk đầu tiên luôn được lấy. Số từ đếm **cả tiền tố**, vì tiền tố chiếm ngân
sách thật khi gửi cho mô hình. Cách đếm này giống hệt cách dựng ngữ cảnh cho mô hình sinh, nên
Recall@1200 từ đo đúng thứ mô hình thật sự đọc.

**Hai tiêu chí trích xuất, chấm ở mức Điều.** *Khớp hoàn toàn* (chính) = trích đủ gold và không
trích thừa. *Đủ gold* (phụ) = trích đủ gold, cho phép thừa [results/bao_cao_so_sanh.md]. Lượt bị cắt
cụt ở trần 384 token và lượt cho câu trả lời không hợp lệ **vẫn nằm trong mẫu số**, tính là sai.

**Hiệu số: bootstrap ghép cặp, phân tầng.** Với hai nhánh A và B chấm trên cùng n câu:

> dᵢ = xᵢᴮ − xᵢᴬ  cho từng câu *i*
> hiệu = (1/n) · Σ dᵢ

Mỗi lần lặp: trong **từng nhóm câu hỏi**, rút lại đúng số câu của nhóm đó, có hoàn lại; gộp các chỉ
số rút được rồi lấy trung bình của *d*. Lặp **1.000 lần**, seed cố định 2026. Khoảng tin cậy 95% là
**phân vị** 2,5 và 97,5 của 1.000 trung bình đó. Ghép cặp vì cùng một câu hỏi chạy qua cả hai nhánh,
nên phương sai giữa các câu bị khử. Phân tầng vì năm nhóm câu hỏi có cỡ rất lệch, từ 9 đến 50 câu;
rút mẫu không phân tầng sẽ để nhóm lớn lấn át.

**Tỉ lệ đơn lẻ: Wilson 95%.** Dùng cho độ khớp của bộ trích xuất so với nhãn tay, vì n nhỏ (40 và
120) và tỉ lệ gần biên; khoảng Wald sẽ cho cận vượt ngoài [0; 1]
[results/kiem_regex_trich_dan.md].

**So nhiều cặp: McNemar + Holm–Bonferroni.** Khi so từng cặp phương pháp trên dãy nhị phân ghép cặp,
p-value dùng McNemar chính xác hai phía (`eval/cham.py:184`), rồi hiệu chỉnh Holm–Bonferroni cho số
phép so (`eval/cham.py:196`, dùng ở `eval/bang_day_du.py:318` và `eval/cham_trich_dan.py:132`).

### Đã thử những gì, và bỏ gì

| Đã thử | Kết cục | Lý do |
|---|---|---|
| Dùng chính mô hình 4B làm **giám khảo** gắn cờ nhóm `xuyen_khoan` | **Bỏ ở mức kết luận nhị phân** | Ba câu bị gắn `dat=False` nhưng hai câu có trường `ly_do` nói ngược lại chính kết luận, một câu sai sự thật. Từ đó mọi cờ tự động **chỉ gắn cờ, không bao giờ tự xoá câu** [results/nhat_ky_sua_loi.md] |
| Chỉ **một tiêu chí** trích dẫn ("đúng toàn phần", phạt cả trích thừa) | **Thêm tiêu chí phụ** | Một tiêu chí duy nhất phạt cả việc trích thừa, trộn hai loại lỗi khác nhau. Từ 30/10 mọi bảng báo hai cột [results/nhat_ky_sua_loi.md] |
| Chấm trích dẫn **không áp bảng cặp tương đương** | **Sửa, chấm lại** | Mô hình dẫn bản hợp nhất cùng Điều, cùng khoản, nguyên văn giống hệt thì bị chấm sai, trong khi tầng truy hồi lại tính là trúng. Chấm lại, không sinh lại [results/nhat_ky_sua_loi.md] |
| Độ đo **"gold nằm trọn trong một chunk"** (ngưỡng 0,9) | **Viết ra nhưng không báo cáo** | Độ đo này thiên về B theo thiết kế; mã có ghi rõ điều đó ngay trong docstring (`eval/cham.py:80`). Dùng nó sẽ là tự cho điểm |
| **k cố định** thay vì ngân sách từ | **Bỏ** | Trung vị chunk của B là 97 từ, của A là 300 [results/local_gpu/khoi_so.md]. Cùng k nghĩa là B được đọc ít chữ hơn hẳn; ngân sách từ mới so công bằng |
| Đếm ngân sách theo **ký tự** | **Bỏ, đếm theo từ, kể cả tiền tố** | Tiền tố chiếm chỗ thật trong prompt; không đếm nó là tự cho B thêm ngân sách |
| **Lời nhắc P1** cấm tự đặt số Điều | **Bỏ: có tác dụng trên 110 câu nhưng không lặp lại trên bộ 170 câu (+0,006)** | B +0,064 [+0,018; +0,118] [results/bao_cao_so_sanh.md] |
| **E2n** gắn lại nhãn khoản trong khối mở rộng | **Có tác dụng, chưa hơn B** | E2n − E2 = +0,073 [+0,009; +0,136]; so với B vẫn −0,027 [−0,091; +0,045], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md] |
| **Mô hình 8B** thay 4B | **Không giúp** | B: −0,0545 [−0,1364; +0,0273], chưa có ý nghĩa thống kê; E3: −0,1182 [−0,1909; −0,0455], xấu đi có ý nghĩa [results/nhat_ky_sua_loi.md] |
| **Ngân sách** 600 / 1.800 / 2.400 từ | **Không đổi có ý nghĩa** | B·2.400 − B·1.200 = −0,018 [−0,082; +0,036] [results/bao_cao_so_sanh.md] |
| **Bloc** bỏ cụm sáo khỏi chuỗi đem nhúng | **Không tác dụng** | R@5 +0,000; MRR −0,001 [−0,005; +0,002] [results/bao_cao_so_sanh.md] |
| **Rerank** và **tinh chỉnh mô hình nhúng** | **Rerank: đã thử ở tầng truy hồi trên 110 câu, thứ tự A và B đổi theo mô hình xếp hạng lại; tinh chỉnh mô hình nhúng: chưa làm** | Chỉ có số rerank trong thí nghiệm độ dài chunk ngoài thiết kế gốc [thuc_nghiem/ket_qua/metrics.md] |

### Làm như thế nào

1. Dựng chunk cho từng cách phân chia, ghi ra `data/chunks/`.
2. Nhúng thành chỉ mục trong `data/index/`, một thư mục một cấu hình.
3. **Chốt chặn chỉ mục** trước mọi lần đánh giá: `python -m rag.kiem_chi_muc` so từng tệp chunk với
   chỉ mục tương ứng theo số chunk, vân nội dung của toàn bộ chunk theo đúng thứ tự và kích thước `emb.f32`; lệch
   là thoát mã 1 và dừng [docs/do-an.md]. Chốt chặn này có vì đã từng xảy ra chuyện sửa cài đặt làm
   tệp chunk đổi mà chỉ mục vẫn là bản cũ, trong khi lệnh vẫn báo thành công.
4. Truy hồi 110 câu, chấm bằng các công thức ở trên.
5. Sinh câu trả lời, **lưu lại toàn bộ** vào `results/gen/` — nên mọi lần chấm lại đều chấm trên
   cùng văn bản câu trả lời, không sinh lại [docs/do-an.md].
6. Chấm trích xuất bằng bộ bóc regex, có bảng cặp tương đương, hai tiêu chí.
7. Tính hiệu số và khoảng tin cậy bằng bootstrap ghép cặp phân tầng.

Hai ràng buộc chạy xuyên suốt: sinh ở nhiệt độ 0 với seed cố định, một slot, tắt cache prompt, để
chạy lại ra đúng kết quả cũ [docs/do-an.md]; và mọi số trong tài liệu này đều đọc ra từ tệp kết quả,
không tính lại bằng tay.

### Chạy lại bảng đối chứng trên máy

Bảng ở mục 3b sinh ra bằng một lệnh. Không cần GPU, không cần `llama-server`, không sinh câu trả
lời — chỉ nhúng 110 câu hỏi rồi tìm trong năm chỉ mục có sẵn. Mất khoảng 30 giây.

Trong Git Bash, tại gốc repo:

```bash
export PYTHONUTF8=1
KET_QUA_DIR=results/local_gpu .venv/Scripts/python -m eval.doi_chung
```

Trên Linux hoặc macOS thì đổi `.venv/Scripts/python` thành `.venv/bin/python`.

Ba điều cần biết trước khi gõ:

1. **`PYTHONUTF8=1` là bắt buộc.** Thiếu nó thì chốt chặn chỉ mục chết ngay với
   `UnicodeDecodeError` vì `open()` dùng cp1252 trên Windows [docs/do-an.md].
2. **`KET_QUA_DIR` quyết định ghi vào đâu.** Đặt `results/local_gpu` để kết quả nằm cùng bộ số
   chính. Bỏ biến này đi thì ghi vào `results/`, tức lẫn với bộ VPS. Đặt sang thư mục khác nếu chỉ
   muốn thử mà không đụng số gốc.
3. **Có kiểm soát dựng sẵn.** Script chấm lại cả A và B rồi so với
   [results/local_gpu/metrics_truy_hoi.csv]; lệch quá 0,0005 là nó dừng và **không ghi tệp nào**.
   Nên nếu lệnh chạy xong mà có tệp ra thì A và B đã khớp đúng 0,6909 và 0,7909.

Lệnh ghi ra ba tệp:

| tệp | nội dung |
|---|---|
| `results/local_gpu/doi_chung_tien_to.md` | bảng đọc được, năm độ đo, kèm McNemar và Holm |
| `results/local_gpu/doi_chung_tien_to.csv` | số thô dạng dài: điểm từng cấu hình và từng hiệu số, mọi tập con |
| `results/local_gpu/doi_chung_tien_to.jsonl` | **điểm từng câu** cho cả năm cấu hình — để kiểm lại phân ly, chạy lại McNemar hay Holm mà không phải chấm lại |

Muốn xem riêng chốt chặn chỉ mục trước khi chạy:

```bash
PYTHONUTF8=1 .venv/Scripts/python -m rag.kiem_chi_muc
```

Phải ra `chỉ mục khớp tệp chunk: 17/17` và thoát mã 0. Khác 0 thì dừng, đừng tự sửa chỉ mục.

---

## Mười câu hỏi hội đồng

**1. B hơn A bao nhiêu, và con số đó có chắc không?**
Trích xuất khớp hoàn toàn 0,5364 so với 0,2091, hiệu +0,3273 [+0,2364; +0,4091]; truy hồi R@5
0,7909 so với 0,6909, hiệu +0,1000 [+0,0273; +0,1636] [results/local_gpu/metrics_trich_dan.csv],
[results/local_gpu/metrics_truy_hoi.csv]. Cả hai khoảng tin cậy đều không chứa 0. Kết luận lặp lại ở cả bốn
seed của A, với E − A từ +0,3182 đến +0,3545 [results/local_gpu/thu_them/chi_tiet_cau.jsonl].

**2. Gold dựng theo Điều thì B thắng là đương nhiên chứ gì?**
Có 34 câu gold cố ý không trùng ranh giới chunk nào của B. Trên tập đó B hơn A +0,4412 [+0,3235;
+0,5588] ở trích xuất, **lớn hơn** mức +0,2763 trên 76 câu gold trùng ranh giới
[results/local_gpu/metrics_trich_dan.csv]. Nếu gold thiên vị B thì khoảng cách phải co lại, không phải nới
ra. Ở tầng truy hồi số liệu cũng không ủng hộ nghi vấn: trên tập trung lập, R@5 của B hơn A +0,1176, không ít hơn mức +0,0921
trên gold trùng ranh giới; khoảng tin cậy chạm 0 vì chỉ có 34 câu [results/local_gpu/metrics_truy_hoi.csv].

**3. Vậy B thắng nhờ ranh giới hay nhờ tiền tố nhãn?**
Tách được một nửa. Ở **tầng truy hồi**, ba chỉ mục đối chứng đã được chấm ngày 27/11
(`python -m eval.doi_chung`): đổi ranh giới mà không thêm tiền tố đã được +0,2091 [+0,1182; +0,3000]
ở R@600t, còn đạt 0,05 sau Holm; tác dụng của tiền tố thì chưa đo được, B − B− ở R@5 chỉ là +0,0091
tức một câu trên 110, McNemar p = 1,000 [results/local_gpu/doi_chung_tien_to.md]. Ở **tầng trích
xuất** thì chủ yếu nhờ nhãn: gắn nhãn cho A thì 0,209 lên 0,445, bỏ nhãn của B thì 0,536 còn 0,255; phần B còn hơn A gắn nhãn là 0,091, chưa chắc chắn (p = 0,076). Đừng nói "tiền tố vô
dụng": ở ngân sách 600 từ nó có hại đo được, và trên 34 câu gold trung lập nó đi xa đúng bằng ranh
giới (A_H = B− = 0,8529).

**4. B có hơn C không?**
Ở truy hồi thì **không**: R@5 +0,0364 [−0,0273; +0,1000] và MRR +0,0148 [−0,0497; +0,0839], cả hai
chưa có ý nghĩa thống kê [results/local_gpu/metrics_truy_hoi.csv]. Ở trích xuất thì có, +0,3636 [+0,2636;
+0,4545] [results/local_gpu/metrics_trich_dan.csv]. Trên 34 câu gold trung lập, C còn truy hồi tốt hơn B,
R@5 0,9412 so với 0,8824 [results/local_gpu/metrics_truy_hoi.csv]. Cách gom câu lấy đúng đoạn gần bằng B;
nó chỉ không nói được đoạn đó là Điều nào.

**5. Chỗ nào B thua?**
Hai chỗ. Nhóm `dan_chieu` 9 câu: A 0,333 so với B 0,111, hiệu −0,222 [−0,556; +0,000], khoảng tin
cậy chạm 0 và n nhỏ [results/bao_cao_so_sanh.md]. Và MRR của nhóm `xuyen_khoan`: A 0,577 so với B 0,417
[results/bao_cao_so_sanh.md] — mỗi khoản là một chunk riêng nên chúng cạnh tranh nhau, làm tụt hạng của
khoản gold đầu tiên. Recall@5 và trích xuất của B ở nhóm này vẫn cao hơn.

**6. Điều dài thì sao?**
Đây là chỗ B thắng đậm nhất: 0,7368 so với 0,0000 của A trên 19 câu, hiệu theo chiều A − B là
−0,7368 [−0,8947; −0,5263] [results/local_gpu/metrics_trich_dan.csv]. A không trích đúng câu nào. Truy hồi
thì gần như không phân biệt: R@5 của B 0,6316 so với A 0,4737 [results/local_gpu/metrics_truy_hoi.csv].

**7. Mở rộng ngữ cảnh lên Điều cha có giúp không?**
Ngược lại, có hại. B+, E2 và E3 đều rơi từ 0,7368 xuống 0,3158 ở nhóm `dieu_dai`, mất −0,4211
[−0,6842; −0,1053] [results/local_gpu/metrics_trich_dan.csv], trong khi R@5 không đổi, vẫn 0,6316
[results/local_gpu/metrics_truy_hoi.csv]. Nguyên nhân là nhãn "Điều N" chỉ đứng ở đầu khối mở rộng nên mô
hình gán khoản sang Điều khác; 9 trong 10 câu "B đúng, E2 dẫn sai" là dẫn nhầm Điều
[results/bao_cao_so_sanh.md]. Gắn lại nhãn khoản trong khối (E2n) đưa nhóm này về 0,6842
[results/local_gpu/thu_them/chi_tiet_cau.jsonl].

**8. Độ dài chunk ảnh hưởng thế nào?**
B tốt hơn A ở mọi giới hạn N, và khoảng cách nới rộng theo N: R@5 +0,028 ở N=100, +0,182 ở N=500
[thuc_nghiem/ket_qua/metrics.md]. A đạt đỉnh ở N=200–300 rồi tụt còn 0,600 ở N=500, còn B tăng đơn
điệu lên 0,782; B gốc với ngưỡng 350 cho 0,791 [thuc_nghiem/ket_qua/metrics.md]. Trích xuất cho các
cấu hình độ dài này: chưa đo.

**9. Kết quả có tái lập được không?**
Ở tầng chunk và truy hồi thì có. Cài sạch vào thư mục trống cho đúng ba số của B — 0,791, 0,782,
0,579 [results/local_gpu/kiem_cai_sach.md]; vân chunk trùng 20/20 tệp; bảng truy hồi trùng 925/952 dòng, 27
dòng lệch đều dính D và quy về đúng 1 câu trên 110 [results/local_gpu/buoc0.md]. Ở tầng sinh thì **không**:
cùng 10 câu, ngữ cảnh trùng 10/10 nhưng câu trả lời trùng từng ký tự chỉ 6/10 giữa hai máy
[results/local_gpu/buoc0.md]. Trên cùng một máy GPU thì sinh là tất định, chạy lại trùng 10/10.

**10. Vậy khuyến nghị cuối cùng là gì?**
Dùng B làm mặc định cho hỏi đáp văn bản quy phạm pháp luật, và **giữ tiền tố nhãn** — đó là chỗ sinh
ra phần lớn lợi thế, chứ không phải chỗ cắt. Nếu cần ngữ cảnh rộng hơn cho điều dài thì mở rộng lên
Điều cha **kèm gắn lại nhãn khoản**, theo cách E2n; không gắn lại nhãn thì đừng mở rộng. Hai chỗ
phải nói trước là nhóm `dan_chieu` và nhóm văn bản không chia Điều: cách phân chia văn bản không
chữa được, lời nhắc P1 chỉ nâng nhóm không chia Điều lên 0,133 [results/bao_cao_so_sanh.md].
