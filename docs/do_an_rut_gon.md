# Phân chia văn bản quy phạm pháp luật cho RAG (bản rút gọn)

Bản này bám đề cương của quyển (Google Doc). Nó giữ lại các thử nghiệm cần cho kết luận và tách riêng phần
em tự làm được. Số liệu lấy từ `results/local_gpu/` (bộ số chính của quyển) và `thuc_nghiem/ket_qua/`.
Mọi hiệu số lấy phương pháp đang xét trừ B (số âm là kém B), trừ bảng tóm tắt ở mục 5, mục 5.1 và bảng 5.4 lấy sau khi sửa trừ trước khi sửa.
Khoảng tin cậy 95% bằng bootstrap ghép cặp 1.000 lần, phân tầng theo nhóm câu hỏi [37]. Khoảng chứa 0 thì **không kết luận**.

---

## 1. Bài toán

Hỏi đáp VBQPPL tiếng Việt theo kiến trúc RAG [3, 11]. Câu trả lời phải trích dẫn đúng số hiệu, Điều, khoản.
LLM dễ bịa căn cứ pháp lý [2, 4]. Vì vậy đơn vị truy hồi cũng chính là đơn vị trích dẫn, và cách cắt văn bản
(chunking) quyết định cả hai.

**Câu hỏi:** cắt theo cấu trúc Điều → khoản → điểm có tốt hơn các cách cắt thông dụng không? Có thể cải tiến
bản tham chiếu [23] ở chỗ nào?

## 2. Thiết lập (giữ cố định cho mọi phương pháp)

| Thành phần | Giá trị |
|---|---|
| Kho | 80 văn bản từ vbpl.vn (trong đó 10 văn bản hành chính), khoảng 1,54 triệu từ |
| Câu hỏi | 110 câu chính (5 nhóm; chốt từ 183 câu nháp, trợ lý AI gợi ý viết lại, người duyệt tay) và 35 câu "chunk con" |
| Nhúng | halong_embedding [33], cosine, 50 ứng viên |
| Sinh | Qwen3-4B-Instruct Q4_0 qua llama.cpp [35], nhiệt độ 0, ngữ cảnh tối đa 1.200 từ |
| Độ đo truy hồi | Recall@k, Recall@W từ, MRR trong 10 chunk đầu [36]; "trúng" khi phủ ≥ 0,5 gold, câu có hai đoạn gold thì cả hai đều phải đạt |
| Độ đo sinh | Trích dẫn đúng: tập Điều được dẫn trùng khớp gold, không thiếu, không thừa; mẫu số là toàn bộ câu hỏi nên từ chối và cắt cụt đều tính chưa đúng. Mức khoản đòi trùng khớp cả tập khoản |
| Bộ trích xuất trích dẫn | So với nhãn tay 120 câu: khớp cả câu 0,825; F1 theo từng trích dẫn 0,992 (Điều), 0,989 (khoản), 0,919 (điểm) |

Chỉ **cách phân chia** thay đổi giữa các phương pháp.

## 3. Phương pháp so sánh (đã tối giản)

| Ký hiệu | Cách cắt | Vai trò |
|---|---|---|
| A | Cửa sổ cố định 300 từ | Đường cơ sở |
| C | Gom câu tới 300 từ | Đường cơ sở |
| D | Ngữ nghĩa, phân vị 95 [32] | Đường cơ sở |
| B+ | Điều → khoản → điểm; khi sinh mở rộng lên Điều cha | **Bản tham chiếu**: hai bước của [23], do đồ án ghép và cài lại |
| **B** | Điều → khoản → điểm, tiền tố số hiệu và tên Điều; đưa thẳng chunk cho mô hình sinh | **Phương pháp của đồ án** |

**Không đưa vào phần kết luận** (giữ ở phụ lục làm nhật ký): các biến thể E, E2, E2n, E3, E3b, mô hình 8B, ngân sách 600–2.400 từ, thay seed. Lý do: không biến thể nào hơn B với khoảng tin cậy không chứa 0
trên bộ chính. (Lời nhắc P1 có hơn B, +0,064, nhưng không lặp lại trên bộ câu mới, xem mục 5.5.) Riêng "lặp câu dẫn vào chuỗi nhúng" làm **giảm** MRR 0,250 [−0,422; −0,078]. Kết quả âm này đáng
ghi lại một dòng.

## 4. Kết quả chính

**Truy hồi, 110 câu**

| PP | Recall@5 | MRR | PP − B (R@5) |
|---|---:|---:|---|
| A | 0,691 | 0,486 | −0,100 [−0,164; −0,036] |
| C | 0,755 | 0,564 | −0,036 [−0,091; +0,018], *chưa kết luận* |
| D | 0,709 | 0,550 | −0,082 [−0,155; −0,009] |
| **B** | **0,791** | **0,579** | — |

**Trích dẫn đúng, 110 câu**

| PP | Trích dẫn đúng | So với B |
|---|---:|---|
| A | 0,209 | −0,327 [−0,409; −0,236] |
| B+ (tham chiếu) | 0,436 | −0,100 [−0,173; −0,018] |
| **B** | **0,536** | — |

Ở tầng truy hồi, chưa thấy khác biệt giữa B và C; mức B hơn A cũng không bền khi dời điểm bắt đầu cửa sổ. Trên 34 câu gold trung lập, A
kém B 0,118, không ít hơn mức 0,092 trên gold trùng ranh giới, nên không có dấu hiệu B thắng nhờ cách định nghĩa đáp án.
Ở tầng trích dẫn, B hơn A, C, D rõ rệt, phần lớn vì mỗi chunk mang sẵn "địa chỉ" pháp lý (số hiệu, Điều, khoản). Khi gắn nhãn cho
A, C, D thì ở mức Điều chênh lệch không còn chắc chắn, còn ở mức khoản cả ba vẫn kém B từ 0,109 đến 0,182. Nhãn lấy theo Điều chứa
từ đầu tiên của chunk, nên chunk vắt qua nhiều Điều chỉ mang nhãn của Điều đầu.

## 5. Phần em cải tiến được

### Tóm tắt: cải tiến là gì, thử thế nào, ra số nào

**Cách thử chung cho mọi cải tiến:**
1. Giữ nguyên toàn bộ thiết lập ở mục 2 (kho, mô hình nhúng, mô hình sinh, ngân sách 1.200 từ). Mỗi lần chỉ đổi
   **một** chỗ trong cách chia hoặc cách đưa chunk cho mô hình.
2. Đo hai tầng trên cùng câu hỏi: truy hồi (MRR, R@5) và trích dẫn đúng (sinh câu trả lời thật bằng Qwen3-4B).
3. So từng câu với B (ghép cặp), lấy khoảng tin cậy 95% bằng bootstrap 1.000 lần. Khoảng chứa 0 thì chưa kết luận.
4. Chọn cấu hình trên bộ chính (110 câu + 21 câu đơn vị dài, mục 5.2–5.3). Sau đó **kiểm lại trên 170 câu mới
   chưa từng dùng để chọn** (mục 5.5), để biết mức tăng có thật hay chỉ do chọn trên chính bộ đo.

| # | Chỗ yếu (của [23] hoặc B) | Cải tiến | Bộ chính | Bộ 170 câu mới | Kết luận |
|---|---|---|---|---|---|
| 1 | B+ mở rộng chunk lên cả Điều cha khi sinh như [23]. Khối do đồ án dựng chỉ còn nhãn ở cấp Điều, nên mô hình dễ dẫn nhầm Điều (tài liệu của [23] mô tả ngữ cảnh xếp tới khoản) | Đưa thẳng chunk khoản/điểm cho mô hình (B+ → B) | Trích dẫn 0,436 → 0,536, **+0,100 [+0,018; +0,173]**; nhóm Điều dài 0,316 → 0,737 | 0,459 → 0,582, **+0,124 [+0,065; +0,182]** | **Giữ**, lặp lại trên câu mới |
| 2 | Còn 107 đơn vị dài > 350 từ sau Điều/khoản/điểm; B cắt cửa sổ 300 từ, 97% chỗ cắt rơi giữa câu | **P10**: chia ngữ nghĩa trong phạm vi đơn vị, phân vị 10 (chọn từ 24 cấu hình, 4 họ, mục 5.2) | 21 câu: MRR 0,379 → 0,612, **+0,233 [+0,042; +0,419]**; trích dẫn 0,238 → 0,429 (P10), 0,524 (KS·P1N) | 30 câu: MRR 0,533 → 0,652; trích dẫn 0,567 → 0,667, +0,100 [−0,067; +0,267] (đo cùng P1) | **Cùng chiều**, chưa đủ câu để loại 0 |
| 3 | Văn bản không chia Điều (Chỉ thị, Công văn…) bị cắt cửa sổ; mô hình tự đặt số Điều. Truy hồi trúng 14/15 nhưng trích dẫn đúng 0/15 | **KS + N**: gom câu ≤ 100 từ; thêm dòng "(Văn bản này không chia Điều; căn cứ chỉ ghi số hiệu.)" khi sinh | 15 câu: MRR 0,652 → 0,875; trích dẫn 0 → 2/15 | 21 câu: trích dẫn 0 → 0,190, **+0,190 [+0,048; +0,381]** (đo cùng P1); KS·N với lời nhắc gốc 0 → 0,095 | **Dấu hiệu**: chỉ 2–4 câu, và là văn bản hành chính ngoài phạm vi VBQPPL |
| — | Mô hình tự đặt số Điều | Lời nhắc P1 "không tự đặt số Điều" (có sẵn, `eval/thu_them.py`) | 110 câu: 0,536 → 0,600, +0,064 [+0,018; +0,118] | +0,006 [−0,029; +0,041] (KS·P1 so với B); nhóm dẫn chiếu giảm 0,211 → 0,105 | **Không giữ**, không tính là cải tiến |
| — | Muốn "giữ nguyên Điều" | Nâng ngưỡng tách lên 400–500 từ (X450) | MRR +0,068 nhưng trích dẫn 0,518 < B | — | **Loại**: vượt 512 token của mô hình nhúng, ngữ cảnh ít ứng viên |

**Tổng trên 170 câu mới:** B 0,582 → KS·P1N 0,606, +0,024 [−0,018; +0,065], chưa kết luận. Phần lớn câu
(đơn giản, ngoại lệ, Điều dài) không chạm tới đơn vị dài hay văn bản không Điều, nên cải tiến 2 và 3 không đổi
kết quả ở đó. Mức tăng chỉ nằm ở hai nhóm được sửa.

Số liệu gốc:
- Mục 5.1: `results/local_gpu/`.
- Mục 5.2: `thuc_nghiem/ket_qua/tach_doan_dai*.csv`.
- Mục 5.3: `quet_tong.csv`, `sinh_tong.csv`.
- Mục 5.5: `kiem_tra_truy_hoi.csv`, `kiem_tra_sinh.csv`.

Các mục dưới đây trình bày chi tiết từng bước.

### 5.1 So với bản tham chiếu DSC 2026 [23]

1. Thêm tầng **điểm** dưới khoản. Cửa sổ dự phòng là 300 từ không chồng lấn thay vì 256 từ chồng lấn 25%; không gộp mảnh dưới 32 từ.
2. **Bỏ bước mở rộng lên Điều cha khi sinh** (B+ → B). Trích dẫn đúng tăng từ 0,436 lên 0,536,
   tức **+0,100 [+0,018; +0,173]**. Ở nhóm Điều dài, mức tăng là 0,316 → 0,737.
   Nguyên nhân chính là mất nhãn khoản: khối mở rộng do đồ án dựng chỉ còn nhãn ở cấp Điều, nên mô hình dễ dẫn nhầm sang Điều
   khác được nhắc trong thân. Nới ngữ cảnh lên 2.400 từ không giúp; gắn lại nhãn khoản (E2n) thì nhóm Điều dài từ 0,316 lên 0,684.

### 5.2 B gặp đơn vị quá dài thì tách thế nào? (thử nghiệm mới)

**Chỗ yếu của B.** Sau ba tầng Điều, khoản, điểm, vẫn còn **107 đơn vị dài hơn 350 từ** (chiếm 3,8% số từ của
kho). B cắt các đơn vị này bằng cửa sổ cố định 300 từ, nên 97% số chỗ cắt rơi vào giữa câu. Trên 21 câu có đáp án
nằm trong những đơn vị này, MRR của B chỉ đạt **0,379**, trong khi trên bộ chính là 0,579.

**Cách làm.** Chỉ thay đúng bước cắt này; mọi thứ khác của B giữ nguyên. Không đưa thêm phương pháp mới: dùng
lại bốn cách đã có trong đồ án, mỗi cách **nhích dần một tham số** để tìm điểm tốt nhất.

| Họ | Lấy từ | Tham số nhích dần |
|---|---|---|
| W | A: cửa sổ cố định | n = 50 → 300 từ (W300 = B gốc) |
| O | A có chồng lấn | chồng lấn o = 50 → 150 từ |
| S | C: gom nguyên câu | trần n = 50 → 300 từ |
| P | D: ngữ nghĩa [32], chặn trong khoản | phân vị p = 95 → 10 (p càng thấp thì cắt càng nhiều) |

Mã nguồn: `thuc_nghiem/tach_doan_dai.py` (truy hồi) và `thuc_nghiem/tach_doan_dai_sinh.py` (trích dẫn).
Kết quả: `thuc_nghiem/ket_qua/tach_doan_dai*.csv`.

**Kết quả truy hồi trên 21 câu đơn vị dài** (các mức tiêu biểu; bảng đầy đủ 24 cấu hình nằm trong CSV)

| Cấu hình | MRR | Hiệu MRR so với W300 | R@5 | R@600 từ | Mảnh < 50 từ | % chỗ cắt rơi giữa câu |
|---|---:|---|---:|---:|---:|---:|
| W300 (B gốc) | 0,379 | — | 0,571 | 0,381 | 6 | 97,2 |
| W100 (đỉnh họ W) | 0,547 | +0,168 [+0,040; +0,318] | 0,667 | 0,619 | 43 | 97,7 |
| O150 (đỉnh họ O) | 0,456 | +0,077 [−0,005; +0,172] | 0,667 | 0,476 | 0 | 97,3 |
| S50 | 0,549 | +0,170 [−0,008; +0,378] | 0,571 | 0,667 | 1.064 | 35,2 |
| S75 | 0,667 | +0,288 [+0,129; +0,477] | 0,714 | 0,762 | 446 | 22,0 |
| **S100** | 0,623 | **+0,244 [+0,087; +0,425]** | 0,762 | **0,810** | 159 | 12,9 |
| S200 | 0,445 | +0,066 [−0,086; +0,229] | 0,571 | 0,476 | 25 | 4,2 |
| P95 (mức E đã dùng) | 0,474 | +0,095 [−0,058; +0,244] | 0,619 | 0,524 | 4 | 1,1 |
| P50 | 0,503 | +0,124 [−0,022; +0,278] | 0,762 | 0,571 | 3 | 0,7 |
| P30 | 0,583 | +0,204 [+0,024; +0,365] | 0,762 | 0,714 | 3 | 0,6 |
| **P10** | 0,612 | **+0,233 [+0,042; +0,419]** | 0,762 | 0,714 | **3** | **0,5** |

Trên 110 câu chính, mọi cấu hình đều cho R@5 trong khoảng 0,782–0,791 và MRR trong khoảng 0,577–0,579.
Thay đổi chỉ tác động đúng chỗ cần sửa, không làm hỏng chỗ khác.

**Đọc đường cong khi nhích tham số:**
- **W (cửa sổ):** lên xuống thất thường. Cắt ngang câu thì độ dài nào cũng là may rủi.
- **O (chồng lấn):** giúp ít; O50, O100 gần như bằng B, O150 có tăng nhưng khoảng tin cậy chứa 0.
- **S (gom câu):** đỉnh ở 75–100 từ. Nhỏ hơn thì vụn (S50 có 1.064 mảnh dưới 50 từ),
  lớn hơn thì MRR giảm nhưng vẫn trên mức B.
- **P (ngữ nghĩa):** gần như đi ngang từ P95 tới P80, sau đó tăng dần và cao nhất ở **P10–P30**. Mức P95 mà E
  từng dùng nằm ở vùng kém của đường cong. Đây có thể là một lý do E chưa đo ra được lợi ích của việc chia ngữ nghĩa.

**Kiểm ở tầng trích dẫn** (sinh câu trả lời thật, 21 câu, cùng prompt và mô hình)

| Cấu hình | Đạt / Từ chối / Cắt cụt | Trích dẫn đúng | Hiệu so với W300 |
|---|---|---:|---|
| W300 (B gốc) | 14 / 6 / 1 | 0,238 | — |
| S100 | 19 / 1 / 1 | 0,333 | +0,095 [−0,143; +0,333] |
| **P10** | **20 / 1 / 0** | **0,429** | +0,190 [−0,048; +0,429] |

**Kết luận: chọn P10**, vì trích dẫn đúng cao nhất trong ba cấu hình được sinh, dù MRR còn thấp hơn S75 và S100. Đó là chia theo
ngữ nghĩa ở phân vị thấp, giữ ranh giới trong đơn vị, thay cho cửa sổ 300 từ.
- **Truy hồi:** MRR 0,379 → 0,612, hiệu +0,233, khoảng tin cậy **không chứa 0**.
- **Trích dẫn:** cao nhất, 0,238 → 0,429. Số câu từ chối giảm từ 6 xuống 1. Mẫu 21 câu chưa đủ để khoảng tin
  cậy loại được 0.
- **Ổn định:** vùng P10–P30 cho kết quả gần như nhau. Gần như không cắt
  ngang câu và gần như không tạo mảnh vụn.
- **Phương án đơn giản hơn:** S100, gom nguyên câu tới 100 từ. S100 truy hồi ngang P10 và không cần mô hình
  nhúng lúc cắt. Đổi lại, đỉnh của S hẹp (S200 chỉ còn 0,445) và S100 có 159 mảnh vụn.

**Lưu ý trung thực:** cấu hình tốt nhất được chọn trên chính 21 câu dùng để đo, nên con số có thể hơi lạc quan.
Bằng chứng chính là **hình dạng đường cong** (P cao nhất ở P10–P30; S có đỉnh ở 75–100 từ), không phải một con số
đơn lẻ.

### 5.3 Quét tổng: nhích mọi tham số còn lại để tìm cấu hình tốt nhất

Sau 5.2, đổi tiếp **từng trục một**, giữ mọi thứ khác như B. Đo truy hồi trước, rồi sinh câu trả lời thật cho
các cấu hình dẫn đầu để kiểm trích dẫn. Mã nguồn: `thuc_nghiem/quet_tong.py` (truy hồi, 19 cấu hình) và
`thuc_nghiem/sinh_tong.py` (trích dẫn, 10 biến thể × 131 câu). Kết quả: `thuc_nghiem/ket_qua/quet_tong.csv` và
`sinh_tong.csv`. Kiểm trùng khít: T350W tái tạo đúng B gốc, T350P tái tạo đúng P10. B·goc và B·P1 cho đúng
0,536 và 0,600 như bảng chính, nên lượt sinh tất định.

| Trục | Ký hiệu | Mức thử |
|---|---|---|
| Ngưỡng tách tiếp (`DIEU_TOI_DA`) | T<N>W / T<N>P | 200, 250, 300, **350**, 400, 500, 700 từ; đơn vị còn dài thì W300 (như B) hoặc P10 |
| Văn bản không chia Điều | KP / KS | B cắt cửa sổ 300 từ → P10 ngữ nghĩa / gom câu ≤ 100 từ (S100, mục 5.2) |
| Ghép | X<N> | ngưỡng 400 / 450 / 500 + P10 + KS |
| Lời nhắc | ·P1 | quy tắc "không tự đặt số Điều" (đã có, `eval/thu_them.py`) |
| Nhãn nguồn | ·N | chunk của văn bản không Điều kèm dòng "(Văn bản này không chia Điều; căn cứ chỉ ghi số hiệu.)", chỉ ở tầng sinh |

**Truy hồi** (MRR; hiệu so với B, khoảng tin cậy 95%)

| Cấu hình | R@5 (110) | MRR (110) | MRR (21 đơn vị dài) | MRR nhóm không Điều | Chunk > 350 từ |
|---|---:|---:|---:|---:|---:|
| T200P | 0,746 | 0,578 | 0,579 | 0,652 | 3 |
| T300P | 0,764 | 0,563 [−0,032; −0,003] | 0,608 | 0,652 | 3 |
| **T350W = B** | 0,791 | 0,579 | 0,379 | 0,652 | 16 |
| T350P = P10 | 0,791 | 0,578 | 0,612 [+0,042; +0,419] | 0,652 | 19 |
| T400P | 0,800 | 0,598 [+0,006; +0,035] | 0,578 | 0,652 | 346 |
| T500P | 0,818 | 0,618 [+0,011; +0,074] | 0,469 | 0,652 | 738 |
| T700P | 0,746 | 0,603 | 0,271 | 0,652 | 1.094 |
| KP | 0,791 | 0,587 | 0,612 | 0,712 | 19 |
| **KS** | 0,791 | 0,609 [+0,002; +0,056] | 0,612 [+0,042; +0,419] | **0,875** | 19 |
| X400 | 0,800 | 0,628 [+0,018; +0,080] | 0,578 | 0,875 | 346 |
| X450 | 0,818 | 0,647 [+0,029; +0,107] | 0,551 | 0,875 | 613 |
| X500 | 0,818 | 0,649 [+0,028; +0,113] | 0,468 | 0,875 | 738 |

Ngưỡng dưới 350 làm vụn (T200: 6.915 mảnh < 50 từ) nên Recall@5 giảm. Ngưỡng cao hơn thì truy hồi tăng trên bộ chính
nhưng giảm trên đơn vị dài.

**Trích dẫn đúng** (sinh thật; hiệu so với B·goc)

| Biến thể | 110 câu | 21 đơn vị dài | Nhóm không Điều | Điều tự đặt (không có trong ngữ cảnh) |
|---|---:|---:|---:|---:|
| B·goc (đồ án) | 0,536 | 0,238 | 0/15 | 14/126 |
| B·P1 | 0,600 [+0,018; +0,118] | 0,190 | 2/15 | 10/114 |
| B·N | 0,555 [+0,000; +0,045] | 0,238 | 2/15 | 15/125 |
| KS·goc | 0,545 | 0,429 | 0/15 | 17/130 |
| KS·P1 | 0,591 [+0,009; +0,109] | 0,524 [+0,048; +0,571] | 1/15 | 14/119 |
| **KS·P1N** | **0,600 [+0,018; +0,118]** | **0,524 [+0,048; +0,571]** | 2/15 | **8/113** |
| X400·P1N | 0,545 [−0,055; +0,082] | 0,476 | 2/15 | 9/108 |
| X450·P1N | 0,518 [−0,073; +0,045] | 0,333 | 1/15 | 8/115 |

**Cấu hình cao nhất trên bộ dùng để chọn: KS·P1N (chưa phải khuyến nghị, xem mục 5.5)**
- Chunk: ngưỡng 350 từ; đơn vị còn dài thì P10; văn bản không chia Điều thì gom câu ≤ 100 từ.
- Lời nhắc P1, có nhãn nguồn N.
- Chỉ KS·P1 và KS·P1N hơn B với khoảng tin cậy không chứa 0 trên **cả hai** bộ. Số của KS·P1N:
  - 110 câu: 0,536 → 0,600;
  - 21 câu đơn vị dài: 0,238 → 0,524.
- Số Điều tự đặt giảm từ 14 xuống 8.
- Nhãn N chỉ thêm 1 câu so với KS·P1, nên KS·P1 là phương án gọn hơn mà gần như ngang.

**Truy hồi và trích dẫn cho kết luận ngược nhau ở trục ngưỡng.** X450 có MRR cao nhất (+0,068) nhưng trích dẫn
thấp hơn B. Nguyên nhân chưa kiểm riêng; có thể vì ngân sách 1.200 từ cố định, chunk dài hơn nên ngữ cảnh chứa ít ứng viên hơn. Thêm vào đó,
mô hình nhúng chỉ nhận 512 token (≈ 400 từ): ở T500, 4,6% chunk bị cắt khi nhúng. Vì vậy ngưỡng giữ ở 350.
Cấu hình được chọn theo trích dẫn, vì đó là mục tiêu của bài toán.

### 5.4 Chỗ yếu của B+ (cài lại theo [23]) và B, cách khắc phục

| # | Lỗi | Bằng chứng | Khắc phục | Sau khắc phục |
|---|---|---|---|---|
| 1 | B+ mở rộng lên cả Điều cha khi sinh: khối do đồ án dựng chỉ còn nhãn ở cấp Điều, mất nhãn khoản, nên mô hình dễ dẫn nhầm Điều | B+ trích dẫn 0,436 | Đưa thẳng chunk khoản/điểm (B) | 0,536 (+0,100) |
| 2 | Đơn vị vẫn dài sau Điều/khoản/điểm bị cắt cửa sổ cố định ([23]: 256 từ, B: 300 từ); 97% chỗ cắt rơi giữa câu | MRR 0,379, trích dẫn 0,238 trên 21 câu | P10: chia ngữ nghĩa trong phạm vi đơn vị | MRR 0,612; trích dẫn 0,429 (0,524 khi ghép P1) |
| 3 | Văn bản không chia Điều (Chỉ thị, Công văn…) bị cắt cửa sổ; mô hình tự đặt số Điều | Truy hồi trúng 14/15 nhưng trích dẫn đúng 0/15; 13/15 câu tự ghi số Điều, trong đó 4 câu chép đúng "Điều 5 khoản 2" trong ví dụ của lời nhắc | Gom câu ≤ 100 từ (KS) + quy tắc P1 + nhãn N | MRR nhóm 0,652 → 0,875; trích dẫn 0 → 2/15 |
| 4 | Nâng ngưỡng để "giữ nguyên Điều" vượt giới hạn 512 token của mô hình nhúng, và làm ngữ cảnh ít ứng viên hơn | X450: MRR tăng nhưng trích dẫn giảm | Giữ ngưỡng 350 | — |

Lỗi 3 mới **giảm**, chưa hết: mô hình 4B vẫn tự đặt số Điều ở 8/10 lượt trích của nhóm này. Đây là giới hạn
của mô hình sinh, không phải của cách chia.

**Lưu ý trung thực:** cấu hình được chọn trên chính các câu dùng để đo. Bộ đơn vị dài chỉ có 21 câu và nhóm
không Điều chỉ có 15 câu, nên khoảng tin cậy rộng. Mục 5.5 kiểm lại trên bộ câu mới.

### 5.5 Kiểm lại trên bộ câu hỏi giữ lại (170 câu mới)

**Bộ câu hỏi:**
- 170 câu mới, cùng kho 80 văn bản. Câu hỏi chạm tới 61 văn bản, bộ chính chỉ chạm 42.
- Không đoạn đáp án nào chồng lên bộ chính hay bộ chunk con, nhưng 25 câu có đáp án thuộc 16 Điều mà hai bộ đó đã hỏi tới. Vì vậy gọi là
  bộ giữ lại (held-out), không gọi là bộ độc lập. Bỏ 25 câu này thì B+ vẫn kém B: −0,103 [−0,172; −0,034].
- Sáu nhóm: đơn giản 50, quy tắc kèm ngoại lệ 25, dẫn chiếu 19, Điều dài 25, không chia Điều 21, đơn vị dài 30.

**Cách tạo:**
- Dùng lại bộ chọn gold và bộ viết câu hỏi của bước 4 (`eval/bo_kiem_tra.py`), seed 2027.
- **Người duyệt là AI (Claude), không phải người.** Bộ chính 110 câu do người duyệt.
  - Từ 208 câu nháp: giữ nguyên 77, viết lại 112, xóa 19; dùng 170 câu, 19 câu để dự phòng.
  - Bước duyệt này chưa xét tiêu chí "gold không nằm ở bản cũ", nên bộ còn 8 câu có gold ở bản cũ trong khi bản mới trong kho đã đổi
    nội dung. Bỏ 8 câu này: B+ vẫn kém B 0,124 [−0,191; −0,056]; KS·N hơn B 0,037 [0,000; +0,074], khoảng tin cậy chạm 0.
    Lệnh: `python -m thuc_nghiem.ra_soat ban_cu`.
  - Lý do từng câu nằm trong `eval/kiem_tra_doc_lap/duyet_ai.json`.

Mã chạy: `thuc_nghiem/kiem_tra_doc_lap.py`. Kết quả: `thuc_nghiem/ket_qua/kiem_tra_*.csv`.

**Trích dẫn đúng** (hiệu so với B; trong ngoặc là khoảng tin cậy 95%)

| | B | KS·P1 | KS·P1N |
|---|---:|---:|---:|
| **170 câu** | 0,582 | 0,588 (+0,006 [−0,029; +0,041]) | **0,606 (+0,024 [−0,018; +0,065])** |
| Đơn vị dài (30) | 0,567 | 0,667 | 0,667 (+0,100 [−0,067; +0,267]) |
| Không chia Điều (21) | 0 | 0,048 | **0,190 (+0,190 [+0,048; +0,381])** |
| Dẫn chiếu (19) | 0,211 | 0,105 | 0,105 (−0,105 [−0,263; 0]) |
| Điều dài (25) | 0,840 | 0,800 | 0,800 |
| Đơn giản (50), ngoại lệ (25) | 0,740 / 0,800 | như B | như B |

Truy hồi (MRR, KS so với B): 170 câu +0,023 [−0,010; +0,056]; đơn vị dài 0,533 → 0,652.

**Đọc kết quả:**
- **Còn cùng chiều.** Sửa văn bản không chia Điều (KS + nhãn N) là thay đổi duy nhất có khoảng tin cậy không chứa 0
  trên câu mới (0 → 0,190), nhưng chỉ dựa trên 4 câu (McNemar p = 0,125). P10 cho đơn vị dài vẫn tăng cùng chiều (+0,100 trích dẫn, +0,119 MRR) nhưng 30 câu
  chưa đủ để loại 0.
- **Không giữ được.** Lời nhắc P1 trên bộ chính cho +0,064, trên câu mới chỉ +0,006. Ở nhóm dẫn chiếu, P1 còn
  làm giảm. Ở hai câu bị mất, câu trả lời không còn ghi căn cứ mà chỉ nhắc lại Điều được dẫn tới trong lời văn. Mức tăng tổng từ +0,064
  (bộ chính) còn **+0,024, chưa kết luận** trên câu mới. Đúng như lưu ý ở 5.3: con số chọn trên bộ đo có phần lạc quan.
- **Kết luận sửa lại:** cải tiến có bằng chứng là **bỏ mở rộng lên Điều cha (B)**, và B là phương pháp được khuyến nghị. P10 cho đơn vị dài,
  gom câu kèm nhãn nguồn cho văn bản không chia Điều, và bản gộp KS·N mới là dấu hiệu: KS·N hơn B 0,041 nhưng p sau Holm là 0,26 và được
  chọn sau khi đã xem bộ này. Không coi P1 là cải tiến. KS·N đã được sinh trên bộ này với lời nhắc gốc (0,624) nên không lẫn P1;
  nhưng P10 và KS + N được đo gộp, chưa tách được phần của từng bản sửa trên cả 170 câu.

### 5.6 Độ bền của kết luận và chấm nội dung (theo phản biện)

Đổi từng yếu tố, giữ gold (bộ 170 câu; mô hình sinh đổi trên 87 câu lấy phân tầng). Trích dẫn đúng mức Điều:

| Điều kiện | Số câu | B | B+ | A gắn nhãn | KS·N |
|---|---|---|---|---|---|
| Gốc (halong, Qwen3-4B Q4_0, 80 VB) | 170 | 0,582 | 0,459 | 0,506 | 0,624 |
| Truy hồi BM25 [10] | 170 | 0,618 | – | 0,553 | 0,629 |
| Nhúng bằng BGE-M3 [39] | 170 | 0,553 | 0,465 | 0,524 | 0,565 |
| Kho 205 VB (thêm 125 văn bản đã tải sẵn) | 170 | 0,541 | 0,406 | – | 0,553 |
| Kho 400 VB (thêm tiếp 195 VBQPPL trung ương) | 170 | 0,547 | 0,394 | – | 0,559 |
| Gốc | 87 | 0,563 | 0,494 | 0,460 | 0,586 |
| Qwen3-4B Q4_K_M | 87 | 0,540 | 0,471 | 0,448 | 0,552 |
| Qwen3-8B Q4_K_M | 87 | 0,540 | 0,402 | 0,402 | 0,552 |

- B+ kém B ở mọi điều kiện đã đo (kho 205 −0,135, kho 400 −0,153, 8B −0,138, BGE-M3 −0,088, khoảng tin cậy không chứa 0; riêng 4B Q4_K_M thì chạm 0). Khi đổi điều kiện, KS·N chỉ hơn B ~0,01, khoảng tin cậy đều chứa 0.
- Kho 400 làm mọi phương pháp giảm 0,04–0,06 Recall@5/MRR so với kho 80 (bộ 110 câu: 0,02–0,07), thứ tự theo MRR trên bộ 170 câu không đổi. 195 văn bản thêm lấy từ
  bộ dữ liệu `th1nhng0/vietnamese-legal-documents` (Hugging Face, CC BY 4.0, gốc vbpl.vn), chỉ làm nhiễu, không có câu hỏi riêng. Trên bộ 170 câu, BM25 cho Recall@5 cao hơn truy hồi bằng halong; trên bộ 110 câu thì Recall@5 của B giảm.
- BGE-M3 (đa ngữ, 1.024 chiều; chunk giữ nguyên): 170 câu, R@5/MRR A 0,747/0,535; B 0,800/0,586; C 0,765/0,531; D 0,794/0,566;
  KS 0,794/0,627. 110 câu: A kém B về Recall@5, hiệu −0,100 [−0,164; −0,027]. Recall@5 của B, D, KS gần ngang BM25; trích dẫn của B không tăng
  so với halong (−0,029 [−0,088; +0,029]).
- Holm: A, C, D, B bỏ nhãn (110 câu) và B+ (170 câu) so với B vẫn có ý nghĩa; A/C/D gắn nhãn (0,23; 0,17; 0,42) và KS·N (0,26) thì không; trên 170 câu, A gắn nhãn so với B có p = 0,041 nhưng sau Holm là 0,20.
- Claude chấm 680 câu trả lời (thang 0–1): đúng B 0,818, KS·N 0,815, B+ 0,771, A gắn nhãn 0,732
  (−0,085 [−0,144; −0,026]); đủ B 0,771, KS·N 0,782.
  Chỉ khớp một phần với tầng trích dẫn: B+ và KS·N chưa khác B về nội dung. Đối chiếu một người chấm trên 50 câu:
  khớp 94% ở cả hai tiêu chí, kappa 0,92 và 0,93 (bỏ 6 câu từ chối: 0,87 và 0,89). 9 trong 50 câu đã được trao đổi với chính mô hình giám khảo
  trước khi chấm nên không độc lập.
- Bootstrap lấy mẫu theo văn bản (110 câu nằm trên 42 văn bản, 170 câu trên 61): các kết luận chính vẫn giữ, B+ − B là [−0,191; −0,010]
  trên 110 câu và [−0,180; −0,068] trên 170 câu. Trên 110 câu, D kém B về Recall@5 và A gắn nhãn kém B ở mức Điều thì không còn đủ bằng chứng.
  Lệnh: `python -m thuc_nghiem.ra_soat cum`.

- Bộ 40 câu tác giả đồ án viết theo tình huống đời thường, sau khi đã đọc đoạn đáp án (`eval/cau_hoi_nguoi/mau.csv`; thay cho bản nháp 38 câu của Claude ở
  `ban_nhap_claude.csv`): trùng từ với gold 0,56 (bộ 170: 0,70). Recall@5 của B: truy hồi dày 0,825, BM25 0,800. Trích dẫn
  mức Điều: KS·N 0,550, B 0,500, A gắn nhãn 0,475; mức khoản A gắn nhãn kém B, hiệu −0,175 [−0,325; −0,050].

Số liệu: `thuc_nghiem/ket_qua/bo_sung_*.csv`.

## 6. Hạn chế

- Kho 80 văn bản (kiểm thêm kho 205 và 400 văn bản ở 5.6). Tập đơn vị dài chỉ có 21 câu, nên khoảng tin cậy rộng.
- Câu hỏi do mô hình viết nháp. Bộ chính do người duyệt lại; bộ 170 câu mới do AI duyệt, dùng chung kho với bộ chính. Bộ 40 câu do tác giả
  viết sau khi đọc đáp án. Điểm nội dung chỉ đối chiếu với một người chấm.
- Cả 17 câu xuyên khoản đều có hai khoản trong cùng một Điều, nên mức Điều không đo được việc dẫn đủ hai khoản (B chỉ dẫn đủ 2/17 câu, B+ 5/17, A 1/17).
- Ở 9 câu của bộ chính và 11 câu của bộ 170, đoạn đáp án vắt qua hai khoản nhưng gold chỉ ghi khoản đầu. Chấm lại với đủ hai khoản
  thì mức khoản của B trên bộ chính là 0,355 thay cho 0,382, vẫn cao nhất. Lệnh: `python -m thuc_nghiem.ra_soat hai_khoan`.
- Cả khâu viết câu hỏi lẫn khâu chấm đều chưa có người có chuyên môn pháp luật tham gia.
- P10 được chọn trên chính 21 câu dùng để đo, nên mới là dấu hiệu. Trên bộ 110 câu, KS hơn B rõ nhất ở nhóm văn bản không chia
  Điều (MRR +0,223), tức ngoài phạm vi VBQPPL; trên bộ 170 câu chỉ còn +0,028, khoảng tin cậy chứa 0.
- Câu trả lời của hệ thống chỉ để tham khảo, không thay cho tư vấn pháp lý.
- Chưa xử lý dẫn chiếu chéo và hiệu lực theo thời gian. Nhóm dẫn chiếu: B chỉ trích dẫn đúng 1/9 câu.

## Tài liệu tham khảo dùng ở bản này

Đánh số theo danh mục 39 mục của quyển: [2] Dahl và cộng sự 2024; [3] Lewis và cộng sự 2020; [4] Magesh và cộng
sự 2025; [10] Robertson và Zaragoza 2009; [11] Gao và cộng sự 2023; [23] Nguyễn Lê Minh Hoàng, LawRetrieval DSC 2026; [32] LangChain
SemanticChunker; [33] halong_embedding; [35] llama.cpp; [36] Voorhees 2000; [37] Efron 1979; [39] Chen và cộng sự 2024 (BGE-M3).
