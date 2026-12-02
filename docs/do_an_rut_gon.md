# Phân chia văn bản quy phạm pháp luật cho RAG (bản rút gọn)

Bản này bám đề cương của quyển (Google Doc). Nó giữ lại các thử nghiệm cần cho kết luận và tách riêng phần
em tự làm được. Số liệu lấy từ `results/local_gpu/` (bộ số chính của quyển) và `thuc_nghiem/ket_qua/`.
Hiệu số đi kèm khoảng tin cậy 95% bằng bootstrap ghép cặp 1.000 lần [37]. Khoảng chứa 0 thì **không kết luận**.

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
| Kho | 80 VBQPPL từ vbpl.vn, khoảng 1,54 triệu từ |
| Câu hỏi | 110 câu chính (5 nhóm) và 35 câu "chunk con" |
| Nhúng | halong_embedding [33], cosine, 50 ứng viên |
| Sinh | Qwen3-4B-Instruct Q4_0 qua llama.cpp [35], nhiệt độ 0, ngữ cảnh tối đa 1.200 từ |
| Độ đo truy hồi | Recall@k, Recall@W từ, MRR [36]; "trúng" khi phủ ≥ 0,5 gold |
| Độ đo sinh | Trích dẫn đúng: đúng số hiệu và Điều, không thừa (bộ trích xuất khớp nhãn tay 0,825) |

Chỉ **cách phân chia** thay đổi giữa các phương pháp.

## 3. Phương pháp so sánh (đã tối giản)

| Ký hiệu | Cách cắt | Vai trò |
|---|---|---|
| A | Cửa sổ cố định 300 từ | Đường cơ sở |
| C | Gom câu tới 300 từ | Đường cơ sở |
| D | Ngữ nghĩa, phân vị 95 [32] | Đường cơ sở |
| B+ | Điều → khoản → điểm; khi sinh mở rộng lên Điều cha | **Bản tham chiếu** [23] |
| **B** | Điều → khoản → điểm, tiền tố số hiệu và tên Điều; đưa thẳng chunk cho mô hình sinh | **Phương pháp của đồ án** |

**Không đưa vào phần kết luận** (giữ ở phụ lục làm nhật ký): các biến thể E, E2, E2n, E3, E3b, lời nhắc P1,
mô hình 8B, ngân sách 600–2.400 từ, thay seed. Lý do: không biến thể nào hơn B với khoảng tin cậy không chứa 0
trên bộ chính. Riêng "lặp câu dẫn vào chuỗi nhúng" làm **giảm** MRR 0,250 [−0,422; −0,078]. Kết quả âm này đáng
ghi lại một dòng.

## 4. Kết quả chính

**Truy hồi, 110 câu**

| PP | Recall@5 | MRR | B − PP (R@5) |
|---|---:|---:|---|
| A | 0,691 | 0,486 | +0,100 [+0,036; +0,164] |
| C | 0,755 | 0,564 | +0,036 [−0,018; +0,091], *chưa kết luận* |
| D | 0,709 | 0,550 | +0,082 [+0,009; +0,154] |
| **B** | **0,791** | **0,579** | — |

**Trích dẫn đúng, 110 câu**

| PP | Trích dẫn đúng | So với B |
|---|---:|---|
| A | 0,209 | −0,327 [−0,409; −0,236] |
| B+ (tham chiếu) | 0,436 | −0,100 [−0,173; −0,018] |
| **B** | **0,536** | — |

Ở tầng truy hồi, B ngang C. Ở tầng trích dẫn, B hơn mọi cách khác rõ rệt, vì mỗi chunk mang sẵn "địa chỉ"
pháp lý (số hiệu, Điều, khoản).

## 5. Phần em cải tiến được

### 5.1 So với bản tham chiếu DSC 2026 [23]

1. Thêm tầng **điểm** dưới khoản. Cửa sổ dự phòng là 300 từ thay vì 256.
2. **Bỏ bước mở rộng lên Điều cha khi sinh** (B+ → B). Trích dẫn đúng tăng từ 0,436 lên 0,536,
   tức **+0,100 [+0,018; +0,173]**. Ở nhóm Điều dài, mức tăng là 0,316 → 0,737.
   Nguyên nhân: ngân sách ngữ cảnh cố định. Một Điều dài chiếm hết chỗ của các ứng viên khác, và nhãn khoản
   chìm giữa khối chữ dài.

### 5.2 B gặp đơn vị quá dài thì tách thế nào? (thử nghiệm mới)

**Chỗ yếu của B.** Sau ba tầng Điều, khoản, điểm, vẫn còn **107 đơn vị dài hơn 350 từ** (chiếm 3,8% số từ của
kho). B cắt các đơn vị này bằng cửa sổ cố định 300 từ, nên 97% số mảnh bị cắt ngang câu. Trên 21 câu có đáp án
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

| Cấu hình | MRR | Hiệu MRR so với W300 | R@5 | R@600 từ | Mảnh < 50 từ | % mảnh cắt ngang câu |
|---|---:|---|---:|---:|---:|---:|
| W300 (B gốc) | 0,379 | — | 0,571 | 0,381 | 6 | 97,2 |
| W100 (đỉnh họ W) | 0,547 | +0,168 [+0,040; +0,318] | 0,667 | 0,619 | 43 | 97,7 |
| O150 (đỉnh họ O) | 0,456 | +0,077 [−0,005; +0,172] | 0,667 | 0,476 | 0 | 97,3 |
| S50 | 0,549 | +0,170 [−0,008; +0,378] | 0,571 | 0,667 | 1.064 | 35,2 |
| S75 | 0,667 | +0,288 [+0,129; +0,477] | 0,714 | 0,762 | 446 | 22,0 |
| **S100** | 0,623 | **+0,244 [+0,087; +0,425]** | 0,762 | **0,809** | 159 | 12,9 |
| S200 | 0,445 | +0,066 [−0,086; +0,229] | 0,571 | 0,476 | 25 | 4,2 |
| P95 (mức E đã dùng) | 0,474 | +0,095 [−0,058; +0,244] | 0,619 | 0,524 | 4 | 1,1 |
| P50 | 0,503 | +0,124 [−0,022; +0,278] | 0,762 | 0,571 | 3 | 0,7 |
| P30 | 0,583 | +0,204 [+0,024; +0,365] | 0,762 | 0,714 | 3 | 0,6 |
| **P10** | 0,612 | **+0,233 [+0,042; +0,419]** | 0,762 | 0,714 | **3** | **0,5** |

Trên 110 câu chính, mọi cấu hình đều cho R@5 trong khoảng 0,782–0,791 và MRR trong khoảng 0,577–0,579.
Thay đổi chỉ tác động đúng chỗ cần sửa, không làm hỏng chỗ khác.

**Đọc đường cong khi nhích tham số:**
- **W (cửa sổ):** lên xuống thất thường. Cắt ngang câu thì độ dài nào cũng là may rủi.
- **O (chồng lấn):** gần như không giúp gì.
- **S (gom câu):** đường cong hình chuông, đỉnh ở 75–100 từ. Nhỏ hơn thì vụn (S50 có 1.064 mảnh dưới 50 từ),
  lớn hơn thì lại tụt về mức B.
- **P (ngữ nghĩa):** hạ phân vị từ 95 xuống thì kết quả tăng đều, rồi **đi ngang ở P10–P30**. Mức P95 mà E
  từng dùng nằm ở vùng kém của đường cong. Vì vậy E trước đây chưa đo ra được lợi ích của việc chia ngữ nghĩa.

**Kiểm ở tầng trích dẫn** (sinh câu trả lời thật, 21 câu, cùng prompt và mô hình)

| Cấu hình | Đạt / Từ chối / Cắt cụt | Trích dẫn đúng | Hiệu so với W300 |
|---|---|---:|---|
| W300 (B gốc) | 14 / 6 / 1 | 0,238 | — |
| S100 | 19 / 1 / 1 | 0,333 | +0,095 [−0,143; +0,333] |
| **P10** | **20 / 1 / 0** | **0,429** | +0,190 [−0,048; +0,429] |

**Kết luận: cách tách tốt nhất là P10.** Đó là chia theo ngữ nghĩa, giữ ranh giới trong khoản, ở phân vị thấp
(p = 10–30), thay cho cửa sổ 300 từ.
- **Truy hồi:** MRR 0,379 → 0,612, hiệu +0,233, khoảng tin cậy **không chứa 0**.
- **Trích dẫn:** cao nhất, 0,238 → 0,429. Số câu từ chối giảm từ 6 xuống 1. Mẫu 21 câu chưa đủ để khoảng tin
  cậy loại được 0.
- **Ổn định:** vùng P10–P30 cho kết quả gần như nhau, nên đây không phải một điểm trúng may. Gần như không cắt
  ngang câu (0,5%) và không tạo mảnh vụn.
- **Phương án đơn giản hơn:** S100, gom nguyên câu tới 100 từ. S100 truy hồi ngang P10 và không cần mô hình
  nhúng lúc cắt. Đổi lại, đỉnh của S hẹp (S200 đã tụt về mức B) và S100 có 159 mảnh vụn.

**Lưu ý trung thực:** cấu hình tốt nhất được chọn trên chính 21 câu dùng để đo, nên con số có thể hơi lạc quan.
Bằng chứng chính là **hình dạng đường cong** (P tăng đều rồi đi ngang; S hình chuông), không phải một con số
đơn lẻ.

## 6. Hạn chế

- Kho 80 văn bản. Tập đơn vị dài chỉ có 21 câu, nên khoảng tin cậy rộng.
- Câu hỏi do mô hình viết nháp, người duyệt lại. Bộ trích xuất trích dẫn có độ khớp 0,825.
- Chưa xử lý dẫn chiếu chéo và hiệu lực theo thời gian. Nhóm dẫn chiếu: B chỉ trích dẫn đúng 1/9 câu.

## Tài liệu tham khảo dùng ở bản này

Đánh số theo danh mục 38 mục của quyển: [2] Dahl và cộng sự 2024; [3] Lewis và cộng sự 2020; [4] Magesh và cộng
sự 2025; [11] Gao và cộng sự 2023; [23] Nguyễn Lê Minh Hoàng, LawRetrieval DSC 2026; [32] LangChain
SemanticChunker; [33] halong_embedding; [35] llama.cpp; [36] Voorhees 1999; [37] Efron 1979.
