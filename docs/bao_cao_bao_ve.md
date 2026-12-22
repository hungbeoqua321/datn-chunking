# Báo cáo tổng hợp phục vụ bảo vệ

**Đề tài:** Nghiên cứu phương pháp phân chia văn bản quy phạm pháp luật cho bài toán RAG.

Báo cáo này gom số liệu đã đo của đồ án vào một chỗ, phục vụ việc chuẩn bị trả lời hội đồng.
Mỗi con số đều kèm tên tệp nguồn trong ngoặc vuông. Số nào chưa có trong các tệp nguồn thì ghi
"chưa đo"; báo cáo không ước lượng và không tự tính thêm.

**Nguồn số liệu.** Bộ số chính của quyển là `results/local_gpu/` (RTX 2050, Qwen3-4B-Instruct-2507
Q4_0, sinh tham lam, tất định) [results/bao_cao_so_sanh.md]. Bộ `results/` ở thư mục gốc là bộ VPS, chỉ dùng
để kiểm chứng tái lập [results/bao_cao_so_sanh.md]. Thư mục `results/kaggle/` không tồn tại trên đĩa, nên mọi
số liên quan Kaggle và kho mở rộng 212 văn bản đều ghi "chưa đo".

**Quy ước đọc số.** Dấu phẩy là dấu thập phân. Khoảng tin cậy ghi đủ hai đầu, bootstrap ghép cặp 95%,
1.000 lần, phân tầng theo nhóm câu hỏi [results/bao_cao_so_sanh.md]. Hiệu số có khoảng tin cậy chứa 0 được ghi
rõ là **chưa có ý nghĩa thống kê**.

---

## 1. Bài toán và câu hỏi nghiên cứu

Đồ án đặt bài toán hỏi đáp trên văn bản quy phạm pháp luật tiếng Việt theo kiến trúc RAG. Câu trả lời phải kèm trích dẫn đúng Điều, khoản của văn bản nguồn. Đối tượng nghiên cứu là **cách phân chia văn bản** thành chunk trước khi nhúng. Tập thực nghiệm chính gồm 110 câu hỏi trên 80 văn bản [results/bao_cao_so_sanh.md].

**Ba câu hỏi nghiên cứu** [docs/do-an.md]:

1. Phân chia văn bản bám cấu trúc pháp lý (Điều → Khoản → Điểm) có cho kết quả hỏi đáp tốt hơn phân chia theo số từ cố định không, và tốt hơn bao nhiêu?
2. Lợi thế đó nằm ở loại câu hỏi nào, và đến từ tầng truy hồi hay tầng sinh trích xuất?
3. Chỗ nào cách phân chia theo cấu trúc không tốt hơn?

**Điều kiện thực nghiệm giữ cố định.** Mọi nhánh dùng chung một bộ cài đặt; chỉ cách phân chia văn bản thay đổi [docs/do-an.md].

| thành phần | giá trị cố định | nguồn |
|---|---|---|
| mô hình nhúng | `hiieu/halong_embedding`, revision `b57776031035f70ed2030d2e35ecc533eb0f8f71`, `max_seq_length` 512 token | [docs/do-an.md] |
| số chiều vector nhúng | 768 | [results/local_gpu/buoc0.md] |
| cách truy hồi | pooling mean + Normalize ⇒ vector chuẩn hoá L2, cosine bằng tích vô hướng; không thêm tiền tố `query:`/`passage:` | [docs/do-an.md] |
| k | 50 ứng viên, ngân sách ngữ cảnh 1.200 từ | [results/local_gpu/metrics_truy_hoi.md] |
| mô hình sinh | Qwen3-4B-Instruct-2507, GGUF Q4_0, llama.cpp tag `b11577` | [docs/do-an.md], [results/local_gpu/buoc0.md] |
| nhiệt độ | 0 (giải mã tham lam), `--seed 42`, 1 slot, tắt cache prompt | [docs/do-an.md] |
| n_ctx / độ dài trả lời | 4096 / 384 token | [results/local_gpu/buoc0.md] |
| prompt | một prompt duy nhất, giữ nguyên cho mọi nhánh | [results/local_gpu/metrics_truy_hoi.md] |

**Biến duy nhất thay đổi là cách phân chia văn bản.** Đồ án so sánh năm cách phân chia: A (cửa sổ cố định 300 từ), C (cửa sổ trượt), D (phân chia theo ngữ nghĩa), B (theo Điều → khoản → điểm, mỗi chunk mang tiền tố đường dẫn) và E (B cộng ba thành phần bù ngữ cảnh) [results/bao_cao_so_sanh.md]. Kèm theo là ba biến thể mở rộng ngữ cảnh B+, E2 và E3 [results/bao_cao_so_sanh.md]. Sáu bộ chunk đứng sau tám phương pháp sinh, dựng trên 80 văn bản, seed 0 [results/local_gpu/khoi_so.md].

Kết quả được báo cáo ở hai tầng tách bạch: tầng truy hồi (Recall@5, Recall@1200 từ, hạng nghịch đảo trung bình) và tầng trích xuất trích dẫn, chấm ở mức Điều theo hai tiêu chí "khớp hoàn toàn" và "đủ gold" [results/bao_cao_so_sanh.md]. Lượt bị cắt cụt (chạm 384 token) và lượt câu trả lời không hợp lệ vẫn nằm trong mẫu số [results/bao_cao_so_sanh.md]. Hiệu số dùng bootstrap ghép cặp 95%, 1.000 lần, phân tầng theo nhóm câu hỏi [results/bao_cao_so_sanh.md].

Phạm vi thực nghiệm dừng ở kho 80 văn bản. Kết quả trên kho mở rộng 212 văn bản: chưa đo.

---

## 2. Dữ liệu và bộ câu hỏi

### 2.1 Kho văn bản

Kho dùng cho mọi thực nghiệm gồm **80 văn bản** [results/local_gpu/khoi_so.md], seed 0 [results/local_gpu/khoi_so.md]. Nguồn là vbpl.vn, bản chụp đã chốt kèm trong `docs.zip` [docs/do-an.md]. Bản PDF gốc chỉ có cho **60/80 văn bản** [docs/do-an.md], và chỉ dùng cho thử nghiệm OCR [docs/do-an.md]. Ngoài 80 văn bản này, trang hỏi đáp còn cho phép tìm trong **212 văn bản** đã tải [README.md]; kho 212 này không nằm trong phần đánh giá.

**Cơ cấu theo loại văn bản của cả kho: chưa đo.** Không tệp nguồn nào được phép dùng có bảng đếm theo loại (luật, nghị định, thông tư, thông báo…). Các tệp chỉ cho biết kho có chứa văn bản sửa đổi và văn bản hợp nhất, qua số nhãn Điều sai của B: **35,7% → 1,5% (4/272)** ở nhóm văn bản sửa đổi và **11,7% (43/368) → 3,2% (11/343)** ở nhóm VBHN [results/local_gpu/khoi_so.md]. Kho cũng chứa văn bản không chia Điều, vì có hẳn một nhóm câu hỏi nhắm vào loại này [results/bao_cao_so_sanh.md].

Phần chia nhỏ: với cách phân chia văn bản B, kho 80 văn bản cho **12.718 chunk** [results/local_gpu/khoi_so.md], trung vị **97 từ** [results/local_gpu/khoi_so.md], trong đó **2.781** chunk dưới sàn 50 từ [results/local_gpu/khoi_so.md]. Cửa sổ cố định A cho **5.172 chunk** [results/local_gpu/khoi_so.md]. Cả sáu bộ chunk đều có **0** ký tự bị mất [results/local_gpu/khoi_so.md].

### 2.2 Tập chính 110 câu, năm nhóm

| nhóm | n | ý nghĩa |
|---|---:|---|
| don_gian | 50 [results/local_gpu/khoi_so.md] | đáp án nằm trong một Điều, phần lớn gọn trong một khoản |
| dieu_dai | 19 [results/local_gpu/khoi_so.md] | gold thuộc Điều dài |
| xuyen_khoan | 17 [results/local_gpu/khoi_so.md] | gold trải trên nhiều khoản |
| khong_co_dieu | 15 [results/local_gpu/khoi_so.md] | văn bản không chia Điều |
| dan_chieu | 9 [results/local_gpu/khoi_so.md] | gold gồm cả nguồn và đích của dẫn chiếu |
| **tổng** | **110** [results/local_gpu/khoi_so.md] | |

Cùng cỡ nhóm này xuất hiện lại ở bảng truy hồi [results/local_gpu/metrics_truy_hoi.md] và bảng trích dẫn [results/bao_cao_so_sanh.md], không lệch. Các nhóm nhỏ có 9–19 câu [results/bao_cao_so_sanh.md], nên khoảng tin cậy của chúng rộng; báo cáo gốc xếp mọi kết luận theo nhóm, trừ `dieu_dai` và `xuyen_khoan`, vào mức gợi ý [results/bao_cao_so_sanh.md].

Mỗi lượt chấm giữ nguyên mẫu số 110 câu. Lượt bị **cắt cụt** ở trần 384 token và lượt cho **câu trả lời không hợp lệ** vẫn nằm trong mẫu số [results/bao_cao_so_sanh.md]. Với B, số đó là **103 đạt / 6 không hợp lệ / 1 cắt cụt** [results/bao_cao_so_sanh.md]; với A là **96 / 13 / 1** [results/bao_cao_so_sanh.md].

### 2.3 Gold trung lập — 34 câu

Gold của đồ án được dựng theo đơn vị Điều và khoản. Vì vậy có nghi vấn: gold tự nó đã nghiêng về phương pháp B, do B cắt đúng theo chính các đơn vị đó [results/bao_cao_so_sanh.md]. Để đối chất với nghi vấn này, bộ câu hỏi tách riêng tập **gold trung lập**: những câu mà khoảng gold **không trùng ranh giới chunk nào của B** [results/bao_cao_so_sanh.md]. Trên tập đó, lợi thế của B không còn có thể quy cho việc gold trùng sẵn đường cắt của B.

Tập gold trung lập có **34 câu**, phần còn lại **76 câu** là gold trùng ranh giới [results/local_gpu/khoi_so.md]. Phân bố theo nhóm:

| nhóm | n | gold trung lập | gold trùng ranh giới |
|---|---:|---:|---:|
| don_gian | 50 [results/local_gpu/khoi_so.md] | 16 [results/local_gpu/khoi_so.md] | 34 [results/local_gpu/khoi_so.md] |
| dieu_dai | 19 [results/local_gpu/khoi_so.md] | 6 [results/local_gpu/khoi_so.md] | 13 [results/local_gpu/khoi_so.md] |
| xuyen_khoan | 17 [results/local_gpu/khoi_so.md] | 5 [results/local_gpu/khoi_so.md] | 12 [results/local_gpu/khoi_so.md] |
| khong_co_dieu | 15 [results/local_gpu/khoi_so.md] | 4 [results/local_gpu/khoi_so.md] | 11 [results/local_gpu/khoi_so.md] |
| dan_chieu | 9 [results/local_gpu/khoi_so.md] | 3 [results/local_gpu/khoi_so.md] | 6 [results/local_gpu/khoi_so.md] |
| **tổng** | **110** [results/local_gpu/khoi_so.md] | **34** [results/local_gpu/khoi_so.md] | **76** [results/local_gpu/khoi_so.md] |

Kết quả trên tập này trả lời thẳng nghi vấn. Ở trích dẫn, B hơn A **+0,441 [+0,324; +0,559]** khớp hoàn toàn và **+0,500 [+0,382; +0,618]** đủ gold [results/bao_cao_so_sanh.md]. Ở truy hồi thì không: R@5 của B hơn A **+0,118 [+0,000; +0,235]** trên 34 câu, khoảng tin cậy chứa 0, **chưa có ý nghĩa thống kê** [results/local_gpu/metrics_truy_hoi.md]. Trên 76 câu gold trùng ranh giới, hiệu R@5 là **+0,092 [+0,013; +0,171]**, có ý nghĩa [results/local_gpu/metrics_truy_hoi.md]. Mức R@5 tuyệt đối trên tập trung lập: A 0,765 và B 0,882 [results/local_gpu/metrics_truy_hoi.md].

Dựng gold trung lập cho nhóm `xuyen_khoan` gặp giới hạn của chính văn bản luật. Lọc từ **100** cặp khoản quy tắc–ngoại lệ có dẫn chiếu tường minh, còn **72** cặp liền kề, **54** sau khi bỏ họ phiên bản, **51** chưa dùng làm gold, và **4** sau trần hai câu giữ mỗi văn bản [results/loi_phan_doan.md]. Trong 4 ứng viên cuối, 1 bị giám khảo loại và **3** không có chỗ đặt span [results/loi_phan_doan.md]. Chỉ dựng được **2/3** câu bù, nên chỉ tiêu gold trung lập của nhóm hạ từ 6 xuống **5** [results/loi_phan_doan.md]. Hai nguyên nhân đều thuộc cấu trúc văn bản: khoản quy tắc thường chỉ có một câu (**18/22** ứng viên rụng vì lý do này ở vòng lọc đầu) và khoản dạng danh sách điểm không có chỗ đặt span [results/loi_phan_doan.md].

### 2.4 Các tập phụ

| tập | n | dùng để đo |
|---|---:|---|
| manh_con | 35 [results/local_gpu/khoi_so.md] | chỗ B cắt mất ngữ cảnh, đo các biến thể E |
| manh_con — mất câu dẫn | 15 [results/local_gpu/khoi_so.md] | chunk con mất câu dẫn của phần thân |
| manh_con — tầng cuối | 21 [results/local_gpu/khoi_so.md] | đơn vị phải cắt tiếp ở tầng cuối |
| phien_ban | 11 [results/local_gpu/khoi_so.md] | bản cũ nằm trong bảng tương đương |
| ban_cu_nhieu | 9 [results/local_gpu/khoi_so.md] | bản cũ ngoài bảng tương đương |

Tập **manh_con** gồm 35 câu nhắm vào chỗ phương pháp B cắt mất ngữ cảnh [results/bao_cao_so_sanh.md]. Nó tồn tại vì B tạo rất nhiều **chunk con** ngắn: 2.013 trong 12.718 chunk B mất câu dẫn phần thân, tức 15,8% [results/local_gpu/khoi_so.md]. Trên 35 câu này, R@5 của B là 0,629 [results/local_gpu/metrics_truy_hoi.md], thấp hơn mức 0,791 của B trên 110 câu [results/local_gpu/metrics_truy_hoi.md].

Hai tập còn lại tách riêng hai tình huống nhiều bản của cùng một văn bản. Với **phien_ban** (11 câu), bản cũ nằm trong bảng tương đương nên lấy về **không phải lỗi** [results/local_gpu/metrics_truy_hoi.md]. Với **ban_cu_nhieu** (9 câu), bản cũ nằm ngoài bảng tương đương nên lấy về là nhiễu thật [results/local_gpu/metrics_truy_hoi.md]. Số câu có chunk bản cũ lọt vào ngữ cảnh: ở `ban_cu_nhieu`, A 7/9 và B 9/9 [results/local_gpu/metrics_truy_hoi.md]; ở `phien_ban`, A 7/11, B 8/11, còn B+ chỉ 5/11 [results/local_gpu/metrics_truy_hoi.md].

### 2.5 Ràng buộc của bộ dữ liệu

Bộ câu hỏi và đáp án vàng gắn chặt với đúng bản chụp vbpl.vn trong `docs.zip` [docs/do-an.md]. Crawl lại sẽ ra bản khác, làm lệch số hiệu và số Điều trong gold, và mọi số trong `results/` không tái lập được [docs/do-an.md]. Mọi số trích dẫn còn mang sai số của bộ bóc bằng regex: độ khớp **0,825 [0,747; 0,883]** trên **120** nhãn tay [results/kiem_regex_trich_dan.md]. Số liệu phía kho mở rộng 212 văn bản: **chưa đo** (thư mục `results/kaggle/` không tồn tại trên đĩa).

---

## 3. Các phương pháp phân chia văn bản

Mười cấu hình được đối chiếu dưới đây. Bảng chỉ lấy số từ các tệp nguồn được phép; ô nào nguồn không ghi thì để "chưa đo". Thống kê chunk đo trên 80 văn bản, seed 0; số từ tính trên phần nội dung, không tính tiền tố [results/local_gpu/khoi_so.md].

| phương pháp | số chunk | trung vị từ | khác nhau ở đâu |
|---|---:|---:|---|
| A | 5.172 [results/local_gpu/khoi_so.md] | 300 [results/local_gpu/khoi_so.md] | cửa sổ cố định 300 từ, không chồng lấn, không gắn tiền tố cấu trúc [docs/do-an.md] |
| C | 5.640 [results/local_gpu/khoi_so.md] | 281 [results/local_gpu/khoi_so.md] | cửa sổ trượt [results/bao_cao_so_sanh.md] |
| D | 7.673 [results/local_gpu/khoi_so.md] | 199 [results/local_gpu/khoi_so.md] | phân chia văn bản theo ngữ nghĩa, ranh giới cắt theo vector cụm câu [results/bao_cao_so_sanh.md], [results/local_gpu/buoc0.md] |
| B | 12.718 [results/local_gpu/khoi_so.md] | 97 [results/local_gpu/khoi_so.md] | cắt theo Điều → Khoản → Điểm, Điều hoặc khoản trên 350 từ mới tách tiếp, tiền tố phân cấp lặp ở mọi chunk con [docs/do-an.md] |
| B+ | 12.718 [results/local_gpu/khoi_so.md] | 97 [results/local_gpu/khoi_so.md] | dùng nguyên chunk của B; truy hồi ở mức khoản rồi mở rộng lên cả Điều cha trước khi dựng prompt [docs/do-an.md], [results/local_gpu/khoi_so.md] |
| E | 12.753 [results/local_gpu/khoi_so.md] | 97 [results/local_gpu/khoi_so.md] | B cộng ba thành phần bù ngữ cảnh; cấu hình chính là Eduoi [results/bao_cao_so_sanh.md], [results/local_gpu/khoi_so.md] |
| E2 | 12.753 [results/local_gpu/khoi_so.md] | 97 [results/local_gpu/khoi_so.md] | dựng trên chunk E chỉ giữ tầng cuối cắt ngữ nghĩa (Echi_s), rồi mở rộng khối truy hồi lên cả Điều cha [results/bao_cao_so_sanh.md], [results/local_gpu/khoi_so.md] |
| E2n | chưa đo | chưa đo | như E2, nhưng mỗi dòng khoản trong khối đã mở rộng được gắn lại nhãn "(Điều N khoản k)"; nhãn tính vào ngân sách 1.200 từ [results/local_gpu/thu_them.md] |
| E3 | 12.753 [results/local_gpu/khoi_so.md] | 97 [results/local_gpu/khoi_so.md] | E2 cộng theo dẫn chiếu tường minh một bước [results/bao_cao_so_sanh.md], [results/local_gpu/khoi_so.md] |
| E3b | chưa đo | chưa đo | theo dẫn chiếu một bước trên nền B, không mở rộng lên Điều cha [results/local_gpu/khoi_so.md] |

B+ và E2 không có bộ chunk riêng: B+ dùng chunk B, E2 và E3 dùng chunk Echi_s [results/local_gpu/khoi_so.md]. Khác biệt của chúng nằm ở khâu dựng khối đưa vào prompt, không nằm ở cách phân chia văn bản. E2n và E3b cũng là biến thể ở khâu dựng khối, nên các tệp nguồn không ghi số chunk riêng cho hai cấu hình này.

Về nguồn gốc của B: các tệp nguồn được phép không ghi nhận B là bản tham chiếu dùng lại từ mã nguồn DSC 2026, nên xuất xứ này ghi "chưa đo". Các tệp chỉ mô tả B như một phương pháp cắt theo Điều → Khoản → Điểm có tiền tố phân cấp [docs/do-an.md]. Ngược lại, E là phần do đồ án đề xuất: bốn trường `cau_dan_lap`, `kem_theo`, `vi_tri_manh`, `tong_so_manh` được thêm vào `chunking/base.py` cùng phương pháp E, sau khi bộ chunk A, B, C đã dựng xong [results/local_gpu/buoc0.md]. Bảng thiết kế ban đầu của đồ án chỉ liệt kê A, A+, B, B+ và hai đối chứng truy hồi [docs/do-an.md].

E gồm ba thành phần bù ngữ cảnh cộng thêm vào B [results/bao_cao_so_sanh.md]. Thứ nhất là câu dẫn: phần mở đầu của Điều hoặc khoản được chép lại vào chunk con, vì có 2.013 trong 12.718 chunk B mất câu dẫn phần thân, tức 15,8% [results/local_gpu/khoi_so.md]. Thứ hai là nhãn mảnh, đánh dấu vị trí của chunk con trong đơn vị gốc. Thứ ba là tầng cuối cắt ngữ nghĩa: đơn vị quá dài được cắt theo vector cụm câu có chặn độ dài, áp dụng cho 107 đơn vị [results/local_gpu/khoi_so.md]. Ba thành phần này làm số chunk tăng từ 12.718 lên 12.753, trung vị từ giữ nguyên ở 97 [results/local_gpu/khoi_so.md].

Bảy cấu hình E được tách riêng để đo từng thành phần, đo trên tập manh_con 35 câu [results/local_gpu/khoi_so.md]. Eduoi và Etren khác nhau ở chỗ lấy câu dẫn; Eduoi là cấu hình E dùng cho bộ số chính [results/bao_cao_so_sanh.md]. Etat_d tắt phần dẫn Điều, Etat_k tắt phần dẫn khoản [results/nhat_ky_sua_loi.md]. Etat_s tắt tầng cuối cắt ngữ nghĩa, còn Echi_s chỉ giữ tầng cuối cắt ngữ nghĩa và bỏ cả câu dẫn lẫn nhãn mảnh [results/bao_cao_so_sanh.md]. Định nghĩa của Etat_n không được ghi trong các tệp nguồn được phép, nên ghi "chưa đo".

Số của bảy cấu hình trên 35 câu manh_con, tiêu chí khớp hoàn toàn: Eduoi 0,286, Etren 0,257, Etat_d 0,314, Etat_k 0,343, Etat_n 0,286, Etat_s 0,171, Echi_s 0,343 [results/local_gpu/metrics_trich_dan.md]. So với B, chỉ Etat_s xấu đi có ý nghĩa: −0,114 [−0,229; −0,029] [results/bao_cao_so_sanh.md]. Echi_s cao nhất, hơn B +0,057 [−0,057; +0,200], khoảng tin cậy chứa 0 nên chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Số lượt bị cắt cụt trên 35 câu cũng tách hai nhóm: Etat_s 2, Eduoi 1, Etren 1, Etat_d 1, Etat_n 1, còn Etat_k 0 và Echi_s 0 [results/local_gpu/khoi_so.md]. Ba cấu hình không chép câu dẫn của khoản là B, Etat_k và Echi_s, và cả ba đều không bị cắt cụt ở câu mc031 [results/nhat_ky_sua_loi.md].

Chênh lệch giữa B và E về cách cắt nhỏ, nhưng cách trình bày khối lại quyết định kết quả trích xuất. Mở rộng lên Điều cha mà không gắn lại nhãn khoản làm trích dẫn giảm: B+ và E2 đều đạt 0,436 so với 0,536 của B, hiệu −0,100 [−0,173; −0,018] [results/bao_cao_so_sanh.md]. Gắn lại nhãn khoản thì E2n hơn E2 +0,073 [+0,009; +0,136] [results/local_gpu/khoi_so.md]. E2n so với B vẫn là −0,027 [−0,091; +0,045], chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md].

---

## 4. Kết quả

---

### 4.1 Truy hồi trên 110 câu

Bảng dưới lấy từ lượt chạy local GPU, 110 câu, 8 phương pháp phân chia văn bản. Hiệu số dùng bootstrap ghép cặp 95%, mốc so sánh là B [results/local_gpu/metrics_truy_hoi.md].

| phương pháp | R@5 | R@1200 từ | hạng nghịch đảo trung bình (MRR) | hiệu R@5 so với B [95% CI] | hiệu R@1200 từ so với B [95% CI] | hiệu MRR so với B [95% CI] |
|---|---:|---:|---:|---|---|---|
| A | 0,691 [results/local_gpu/metrics_truy_hoi.md] | 0,627 [results/local_gpu/metrics_truy_hoi.md] | 0,486 [results/local_gpu/metrics_truy_hoi.md] | −0,100 [−0,164; −0,027] [results/local_gpu/metrics_truy_hoi.md] | −0,155 [−0,227; −0,082] [results/local_gpu/metrics_truy_hoi.md] | −0,093 [−0,151; −0,029] [results/local_gpu/metrics_truy_hoi.md] |
| C | 0,755 [results/local_gpu/metrics_truy_hoi.md] | 0,745 [results/local_gpu/metrics_truy_hoi.md] | 0,564 [results/local_gpu/metrics_truy_hoi.md] | −0,036 [−0,100; +0,027] [results/local_gpu/metrics_truy_hoi.md] | −0,036 [−0,100; +0,027] [results/local_gpu/metrics_truy_hoi.md] | −0,015 [−0,084; +0,050] [results/local_gpu/metrics_truy_hoi.md] |
| D | 0,709 [results/local_gpu/metrics_truy_hoi.md] | 0,700 [results/local_gpu/metrics_truy_hoi.md] | 0,550 [results/local_gpu/metrics_truy_hoi.md] | −0,082 [−0,155; −0,009] [results/local_gpu/metrics_truy_hoi.md] | −0,082 [−0,155; −0,009] [results/local_gpu/metrics_truy_hoi.md] | −0,029 [−0,099; +0,036] [results/local_gpu/metrics_truy_hoi.md] |
| B | 0,791 [results/local_gpu/metrics_truy_hoi.md] | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,579 [results/local_gpu/metrics_truy_hoi.md] | — | — | — |
| B+ | 0,791 [results/local_gpu/metrics_truy_hoi.md] | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,579 [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] |
| E | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,570 [results/local_gpu/metrics_truy_hoi.md] | −0,009 [−0,027; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | −0,009 [−0,027; +0,001] [results/local_gpu/metrics_truy_hoi.md] |
| E2 | 0,791 [results/local_gpu/metrics_truy_hoi.md] | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,579 [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] |
| E3 | 0,791 [results/local_gpu/metrics_truy_hoi.md] | 0,782 [results/local_gpu/metrics_truy_hoi.md] | 0,579 [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_truy_hoi.md] |

Chỉ hai phương pháp khác B có ý nghĩa thống kê ở tầng truy hồi. A kém B ở cả ba chỉ số, rõ nhất là R@1200 từ: −0,155 [−0,227; −0,082] [results/local_gpu/metrics_truy_hoi.md]. D kém B ở R@5 và R@1200 từ, cùng mức −0,082 [−0,155; −0,009] [results/local_gpu/metrics_truy_hoi.md].

Các hiệu số còn lại đều có khoảng tin cậy chứa 0, nên chưa có ý nghĩa thống kê. Cụ thể: D so với B ở hạng nghịch đảo trung bình, −0,029 [−0,099; +0,036]; C so với B ở cả ba chỉ số, R@5 −0,036 [−0,100; +0,027] và MRR −0,015 [−0,084; +0,050]; E so với B ở R@5 −0,009 [−0,027; +0,000] và MRR −0,009 [−0,027; +0,001] [results/local_gpu/metrics_truy_hoi.md]. Báo cáo so sánh ghi cùng các số này theo chiều ngược lại, B − C = +0,036 [−0,027; +0,100] và MRR +0,015 [−0,050; +0,084] [results/bao_cao_so_sanh.md].

B+, E2 và E3 trùng B từng số ở tầng xếp hạng chunk, vì ba biến thể này chỉ đổi cách dựng khối đưa cho mô hình, không đổi cách xếp hạng [results/local_gpu/metrics_truy_hoi.md]. Khoảng cách truy hồi giữa B và A, +0,100 ở R@5, nhỏ hơn nhiều khoảng cách trích xuất trích dẫn, +0,327 [results/bao_cao_so_sanh.md]. Số liệu trên kho mở rộng 212 văn bản: chưa đo.

---

### 4.2 Trích dẫn trên 110 câu

Hai tiêu chí chấm trích dẫn ở mức Điều, báo song song. **Khớp hoàn toàn** (tiêu chí chính): câu trả lời trích đủ mọi đơn vị gold và không trích thừa đơn vị nào [results/bao_cao_so_sanh.md], [results/local_gpu/metrics_trich_dan.md]. **Đủ gold** (tiêu chí phụ): trích đủ mọi đơn vị gold nhưng cho phép trích thừa [results/bao_cao_so_sanh.md]. Mọi lượt bị cắt cụt (chạm 384 token) và mọi câu trả lời không hợp lệ dạng từ chối đều vẫn nằm trong mẫu số [results/local_gpu/metrics_trich_dan.md].

| phương pháp | n | đạt | từ chối | cắt cụt | khớp hoàn toàn | đủ gold | khớp hoàn toàn − A [95%] | khớp hoàn toàn − B [95%] |
|---|---:|---:|---:|---:|---:|---:|---|---|
| A | 110 | 96 | 13 | 1 | 0,209 | 0,255 | — | −0,327 [−0,409; −0,236] |
| C | 110 | 101 | 7 | 2 | 0,173 | 0,218 | −0,036 [−0,127; +0,055] | −0,364 [−0,455; −0,264] |
| D | 110 | 95 | 13 | 2 | 0,191 | 0,227 | −0,018 [−0,100; +0,064] | −0,345 [−0,427; −0,255] |
| B | 110 | 103 | 6 | 1 | 0,536 | 0,645 | +0,327 [+0,236; +0,409] | — |
| B+ | 110 | 98 | 9 | 3 | 0,436 | 0,518 | +0,227 [+0,145; +0,318] | −0,100 [−0,173; −0,018] |
| E | 110 | 104 | 5 | 1 | 0,564 | 0,664 | +0,355 [+0,264; +0,436] | +0,027 [−0,009; +0,073] |
| E2 | 110 | 98 | 9 | 3 | 0,436 | 0,518 | +0,227 [+0,145; +0,318] | −0,100 [−0,173; −0,018] |
| E3 | 110 | 98 | 10 | 2 | 0,491 | 0,536 | +0,282 [+0,200; +0,373] | −0,045 [−0,127; +0,036] |

Nguồn toàn bảng: [results/local_gpu/metrics_trich_dan.md]; các giá trị 0,209 · 0,536 · 0,436 · 0,564 · 0,491 và hiệu +0,327 [+0,236; +0,409] trùng khớp ở [results/bao_cao_so_sanh.md].

Hiệu số theo tiêu chí phụ *đủ gold*, cùng nguồn [results/local_gpu/metrics_trich_dan.md]:

| phương pháp | đủ gold − A [95%] | đủ gold − B [95%] |
|---|---|---|
| C | −0,036 [−0,127; +0,055] | −0,427 [−0,518; −0,327] |
| D | −0,027 [−0,118; +0,064] | −0,418 [−0,500; −0,336] |
| B | +0,391 [+0,300; +0,473] | — |
| B+ | +0,264 [+0,173; +0,355] | −0,127 [−0,200; −0,045] |
| E | +0,409 [+0,318; +0,491] | +0,018 [−0,027; +0,064] |
| E2 | +0,264 [+0,173; +0,355] | −0,127 [−0,200; −0,045] |
| E3 | +0,282 [+0,191; +0,373] | −0,109 [−0,182; −0,027] |

Đọc kết quả. Phân chia văn bản theo cấu trúc tách thành một nhóm riêng: B 0,536 và E 0,564, so với A 0,209, C 0,173, D 0,191 [results/local_gpu/metrics_trich_dan.md]. Hiệu C − A và D − A đều có khoảng tin cậy chứa 0, nên chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. E hơn B +0,027 [−0,009; +0,073] ở khớp hoàn toàn và +0,018 [−0,027; +0,064] ở đủ gold: cả hai đều chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Hai nhánh mở rộng lên Điều cha, B+ và E2, thấp hơn B −0,100 [−0,173; −0,018], còn E3 thấp hơn B −0,045 [−0,127; +0,036], chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md].

Khoảng cách giữa hai tiêu chí cho biết phần trích thừa. Số câu đủ gold nhưng không khớp hoàn toàn là 5 ở A, 12 ở B, 11 ở E, 9 ở B+ và E2, 5 ở C và E3, 4 ở D [results/local_gpu/metrics_trich_dan.md]. Cột từ chối và cột cắt cụt không giải thích được chênh lệch chính: B từ chối 6 câu, A từ chối 13, nhưng hiệu khớp hoàn toàn lên tới +0,327 [results/local_gpu/metrics_trich_dan.md]. Mọi con số ở đây mang sẵn sai số của bộ bóc trích dẫn bằng regex, độ khớp 0,825 [0,747; 0,883] trên 120 nhãn tay [results/kiem_regex_trich_dan.md].

---

### 4.3 Theo 5 nhóm câu hỏi và theo loại gold

#### (a) Năm nhóm câu hỏi

Chỉ số là trích dẫn khớp hoàn toàn ở mức Điều, tiêu chí chính. Cột cuối là tiêu chí phụ đủ gold.

| nhóm | n | A | B | B − A [95% CI] | A đủ gold | B đủ gold | B − A đủ gold [95% CI] |
|---|---:|---:|---:|---|---:|---:|---|
| don_gian | 50 [results/bao_cao_so_sanh.md] | 0,340 [results/local_gpu/metrics_trich_dan.md] | 0,620 [results/local_gpu/metrics_trich_dan.md] | **+0,280 [+0,140; +0,420]** [results/local_gpu/metrics_trich_dan.md] | 0,400 [results/local_gpu/metrics_trich_dan.md] | 0,780 [results/local_gpu/metrics_trich_dan.md] | **+0,380 [+0,240; +0,520]** [results/local_gpu/metrics_trich_dan.md] |
| dieu_dai | 19 [results/bao_cao_so_sanh.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | 0,737 [results/local_gpu/metrics_trich_dan.md] | **+0,737 [+0,526; +0,895]** [results/local_gpu/metrics_trich_dan.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | 0,789 [results/local_gpu/metrics_trich_dan.md] | **+0,789 [+0,579; +0,947]** [results/local_gpu/metrics_trich_dan.md] |
| xuyen_khoan | 17 [results/bao_cao_so_sanh.md] | 0,176 [results/local_gpu/metrics_trich_dan.md] | 0,765 [results/local_gpu/metrics_trich_dan.md] | **+0,588 [+0,353; +0,824]** [results/local_gpu/metrics_trich_dan.md] | 0,294 [results/local_gpu/metrics_trich_dan.md] | 0,941 [results/local_gpu/metrics_trich_dan.md] | **+0,647 [+0,412; +0,882]** [results/local_gpu/metrics_trich_dan.md] |
| khong_co_dieu | 15 [results/bao_cao_so_sanh.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_trich_dan.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | 0,000 [results/local_gpu/metrics_trich_dan.md] | +0,000 [+0,000; +0,000] [results/local_gpu/metrics_trich_dan.md] |
| dan_chieu | 9 [results/bao_cao_so_sanh.md] | 0,333 [results/local_gpu/metrics_trich_dan.md] | 0,111 [results/local_gpu/metrics_trich_dan.md] | −0,222 [−0,556; +0,000] [results/local_gpu/metrics_trich_dan.md] | 0,333 [results/local_gpu/metrics_trich_dan.md] | 0,111 [results/local_gpu/metrics_trich_dan.md] | −0,222 [−0,556; +0,000] [results/local_gpu/metrics_trich_dan.md] |

Đọc bảng (a):

1. Hiệu số có ý nghĩa thống kê ở ba nhóm đầu. Lớn nhất là `dieu_dai`: A không trích đúng câu nào trên 19 câu [results/local_gpu/metrics_trich_dan.md]. Đây là nhóm mà một Điều dài bị cửa sổ cố định cắt qua nhiều chunk, nên nhãn Điều không đi cùng nội dung [results/bao_cao_so_sanh.md].
2. Ở `khong_co_dieu`, cả A và B đều 0,000, hiệu số +0,000 [+0,000; +0,000] nên chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Văn bản nhóm này không chia Điều, mô hình vẫn tự đặt số Điều; nút thắt nằm ở prompt, không nằm ở cách phân chia văn bản [results/bao_cao_so_sanh.md].
3. Ở `dan_chieu`, B thấp hơn A, nhưng khoảng tin cậy −0,222 [−0,556; +0,000] chứa 0 nên chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Với n = 9 [results/bao_cao_so_sanh.md], kết luận nhóm này chỉ nên coi là gợi ý.
4. Số lượt cắt cụt rất nhỏ nên không giải thích được chênh lệch: ở `don_gian` là 1 lượt với A và 1 lượt với B, các nhóm còn lại đều 0 [results/bao_cao_so_sanh.md]. Số câu trả lời không hợp lệ theo nhóm xem bảng hạng mục đạt / từ chối / cắt trần [results/local_gpu/metrics_trich_dan.md].

#### (b) Theo loại gold

Gold trung lập là câu có khoảng gold không trùng ranh giới chunk nào của B [results/bao_cao_so_sanh.md].

| loại gold | n | A | B | B − A [95% CI] | A đủ gold | B đủ gold | B − A đủ gold [95% CI] |
|---|---:|---:|---:|---|---:|---:|---|
| gold trung lập | 34 [results/local_gpu/metrics_trich_dan.md] | 0,206 [results/local_gpu/metrics_trich_dan.md] | 0,647 [results/local_gpu/metrics_trich_dan.md] | **+0,441 [+0,324; +0,559]** [results/local_gpu/metrics_trich_dan.md] | 0,206 [results/local_gpu/metrics_trich_dan.md] | 0,706 [results/local_gpu/metrics_trich_dan.md] | **+0,500 [+0,382; +0,618]** [results/local_gpu/metrics_trich_dan.md] |
| gold trùng ranh giới | 76 [results/local_gpu/metrics_trich_dan.md] | 0,211 [results/local_gpu/metrics_trich_dan.md] | 0,487 [results/local_gpu/metrics_trich_dan.md] | **+0,276 [+0,184; +0,382]** [results/local_gpu/metrics_trich_dan.md] | 0,276 [results/local_gpu/metrics_trich_dan.md] | 0,618 [results/local_gpu/metrics_trich_dan.md] | **+0,342 [+0,237; +0,447]** [results/local_gpu/metrics_trich_dan.md] |

Đọc bảng (b):

1. Phép tách này trả lời câu hỏi gold có thiên vị B hay không, vì gold được dựng theo đơn vị Điều và khoản [results/bao_cao_so_sanh.md]. Trên 34 câu gold trung lập, B vẫn hơn A có ý nghĩa thống kê ở cả hai tiêu chí [results/local_gpu/metrics_trich_dan.md].
2. Hiệu số trên gold trung lập (+0,441) không nhỏ hơn hiệu số trên gold trùng ranh giới (+0,276) [results/local_gpu/metrics_trich_dan.md]. Hai khoảng tin cậy chồng nhau, nên không kết luận được nhóm nào lợi thế hơn.
3. Ở tầng truy hồi, hiệu Recall@5 trên 34 câu gold trung lập là +0,118 [+0,000; +0,235], chứa 0 nên chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Trên 76 câu gold trùng ranh giới, hiệu Recall@5 là **+0,092 [+0,013; +0,171]** [results/bao_cao_so_sanh.md].
4. Hai cột A gần bằng nhau ở hai loại gold: 0,206 và 0,211 khớp hoàn toàn [results/local_gpu/metrics_trich_dan.md]. Cách chia gold này không làm A khó hay dễ hơn, nên khoảng cách còn lại đến từ phía B.

---

### 4.4 Bộ manh_con và tách thành phần của E

Bộ `manh_con` gồm 35 câu [results/local_gpu/khoi_so.md], nhắm đúng vào chỗ B cắt mất ngữ cảnh. Bộ chia hai tập con: tập mất câu dẫn 15 câu và tập tầng cuối 21 câu [results/local_gpu/khoi_so.md]. Đây là bộ duy nhất đo được các thành phần bù ngữ cảnh của E. Theo thiết kế, E là B cộng ba thành phần bù ngữ cảnh: câu dẫn, nhãn mảnh và tầng cuối cắt ngữ nghĩa [results/bao_cao_so_sanh.md]. Số đơn vị tầng cuối của E phải cắt ngữ nghĩa có chặn là 107 [results/local_gpu/khoi_so.md].

#### Bảng 4.4.1 — B, B+, E, E2, E3 trên 35 câu manh_con

Mọi số trong bảng lấy từ [results/bao_cao_so_sanh.md] mục 5.

| cấu hình [results/bao_cao_so_sanh.md] | R@5 | gold trong ngữ cảnh | khớp hoàn toàn | đủ gold | đạt / từ chối / cắt cụt | − B khớp hoàn toàn [95%] | − B đủ gold [95%] |
|---|---:|---:|---:|---:|---|---|---|
| B | 0,629 | 0,629 | 0,286 | 0,457 | 26 / 8 / 1 | — | — |
| B+ | 0,629 | 0,457 | 0,229 | 0,286 | 24 / 11 / 0 | -0,057 [-0,200; +0,086] | **-0,171 [-0,314; -0,029]** |
| E (Eduoi) | 0,600 | 0,600 | 0,286 | 0,400 | 28 / 6 / 1 | +0,000 [-0,143; +0,171] | -0,057 [-0,257; +0,143] |
| E2 | 0,657 | 0,514 | 0,229 | 0,286 | 26 / 9 / 0 | -0,057 [-0,200; +0,086] | **-0,171 [-0,314; -0,029]** |
| E3 | 0,657 | 0,514 | 0,257 | 0,286 | 25 / 10 / 0 | -0,029 [-0,171; +0,114] | **-0,171 [-0,314; -0,029]** |

Đọc bảng: trên 35 câu, không cấu hình nào hơn B ở tiêu chí chính có ý nghĩa thống kê; mọi khoảng tin cậy của cột "− B khớp hoàn toàn" đều chứa 0, nên chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. E đầy đủ bằng đúng B ở khớp hoàn toàn, 0,286 so với 0,286 [results/bao_cao_so_sanh.md]. Ba cấu hình mở rộng lên Điều cha (B+, E2, E3) kém B ở tiêu chí đủ gold có ý nghĩa, cùng mức -0,171 [-0,314; -0,029] [results/bao_cao_so_sanh.md]. E2 và E3 truy hồi tốt hơn B (R@5 0,657 so với 0,629) nhưng gold vào ngữ cảnh lại tụt xuống 0,514 [results/bao_cao_so_sanh.md], vì phần mở rộng ăn mất ngân sách.

#### Bảng 4.4.2 — Tách sáu thành phần của E, 35 câu, trích xuất

Mọi số trong bảng lấy từ [results/local_gpu/metrics_trich_dan.md] mục 4, trừ cột cắt cụt đã đối chiếu với [results/local_gpu/khoi_so.md] khối 6 (trùng nhau).

| cấu hình [results/local_gpu/metrics_trich_dan.md] | khớp hoàn toàn | đủ gold | đạt / từ chối / cắt cụt | − B khớp hoàn toàn [95%] | − B đủ gold [95%] |
|---|---:|---:|---|---|---|
| B (nền) | 0,286 | 0,457 | 26 / 8 / 1 | — | — |
| Eduoi (E đầy đủ) | 0,286 | 0,400 | 28 / 6 / 1 | +0,000 [-0,143; +0,171] | -0,057 [-0,257; +0,143] |
| Etat_s | 0,171 | 0,286 | 24 / 9 / 2 | **-0,114 [-0,229; -0,029]** | **-0,171 [-0,314; -0,029]** |
| Etat_d | 0,314 | 0,371 | 28 / 6 / 1 | +0,029 [-0,143; +0,200] | -0,086 [-0,257; +0,114] |
| Etat_k | 0,343 | 0,486 | 30 / 5 / 0 | +0,057 [-0,057; +0,200] | +0,029 [-0,143; +0,200] |
| Etat_n | 0,286 | 0,400 | 28 / 6 / 1 | +0,000 [-0,143; +0,171] | -0,057 [-0,257; +0,143] |
| Echi_s | 0,343 | 0,514 | 30 / 5 / 0 | +0,057 [-0,057; +0,200] | +0,057 [-0,057; +0,200] |

#### Bảng 4.4.3 — Sáu thành phần ở tầng truy hồi, 35 câu

Mọi số trong bảng lấy từ [results/local_gpu/metrics_truy_hoi.md] mục 3.

| cấu hình [results/local_gpu/metrics_truy_hoi.md] | R@5 | hạng nghịch đảo trung bình | gold trong ngữ cảnh | − B R@5 [95%] |
|---|---:|---:|---:|---|
| B (nền) | 0,629 | 0,492 | 0,629 | — |
| Eduoi | 0,600 | 0,460 | 0,600 | -0,029 [-0,143; +0,086] |
| Etat_s | 0,571 | 0,407 | 0,571 | -0,057 [-0,143; +0,000] |
| Etat_d | 0,600 | 0,460 | 0,600 | -0,029 [-0,143; +0,086] |
| Etat_k | 0,657 | 0,553 | 0,657 | +0,029 [-0,057; +0,114] |
| Etat_n | 0,600 | 0,456 | 0,629 | -0,029 [-0,143; +0,086] |
| Echi_s | 0,657 | 0,549 | 0,686 | +0,029 [-0,057; +0,114] |

Đọc hai bảng thành phần: chỉ một thay đổi đạt ý nghĩa thống kê, là Etat_s với -0,114 [-0,229; -0,029] khớp hoàn toàn và -0,171 [-0,314; -0,029] đủ gold [results/local_gpu/metrics_trich_dan.md]. Hai cấu hình cho số cao nhất là Etat_k và Echi_s, cùng 0,343 khớp hoàn toàn, nhưng khoảng tin cậy so với B vẫn chứa 0 nên chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Ở tầng truy hồi, mọi hiệu so với B đều chứa 0 nên chưa có ý nghĩa thống kê, kể cả Etat_s với -0,057 [-0,143; +0,000] [results/local_gpu/metrics_truy_hoi.md]. Eduoi và Etat_n trùng nhau từng con số ở bảng trích xuất; ở bảng truy hồi hai cấu hình khác nhau ở hạng nghịch đảo trung bình, 0,460 so với 0,456, và ở gold trong ngữ cảnh, 0,600 so với 0,629 [results/local_gpu/metrics_truy_hoi.md].

**Thành phần có tác dụng — tầng cuối cắt ngữ nghĩa.** Bằng chứng là chiều ngược: tắt nó (Etat_s) kéo khớp hoàn toàn từ 0,286 của B xuống 0,171 [results/local_gpu/metrics_trich_dan.md]. Cơ chế: E có 107 đơn vị phải cắt ở tầng cuối [results/local_gpu/khoi_so.md]; khi tắt phần cắt theo ngữ nghĩa, các chunk con bị cắt cứng giữa câu, nên một ý pháp lý nằm vắt qua hai chunk con. Hệ quả đo được là truy hồi tụt (R@5 0,571, thấp nhất trong sáu thành phần [results/local_gpu/metrics_truy_hoi.md]) và khâu sinh xấu đi: từ chối 9 và cắt cụt 2, cao nhất bảng [results/local_gpu/metrics_trich_dan.md]. Trên tập tầng cuối 21 câu, Etat_s chỉ đạt 0,143 so với 0,238 của B [results/local_gpu/khoi_so.md]. Đây là thành phần duy nhất mà nguồn cho kết luận có ý nghĩa thống kê.

**Thành phần có hại — mở rộng lên Điều cha, dùng trong E2 và E3.** Trên tập tầng cuối 21 câu, E2 và E3 chỉ đạt 0,048 khớp hoàn toàn, so với 0,238 của B và 0,333 của Echi_s [results/local_gpu/metrics_trich_dan.md]. Cơ chế đã xác định ở bộ 110 câu: nhãn "Điều N" chỉ đứng ở đầu khối đã mở rộng, nên mô hình gán khoản sang Điều khác [results/bao_cao_so_sanh.md]. Trên 35 câu, phần mở rộng còn ăn ngân sách: R@5 của E2 là 0,657 nhưng gold trong ngữ cảnh chỉ 0,514 [results/bao_cao_so_sanh.md].

**Thành phần chưa cho thấy tác dụng — câu dẫn và nhãn mảnh.** Echi_s chỉ giữ tầng cuối ngữ nghĩa, bỏ bù câu dẫn và nhãn mảnh, mà đạt 0,343 so với 0,286 của E đầy đủ [results/local_gpu/metrics_trich_dan.md]. Hiệu trực tiếp Echi_s − Eduoi **chưa đo**, nên chỉ nói được là bỏ hai thành phần này không làm xấu đi. Cùng hướng đó: trên tập mất câu dẫn 15 câu, E đầy đủ đạt 0,267, thấp hơn B 0,400 và Echi_s 0,400 [results/local_gpu/khoi_so.md]. Tức phần bù câu dẫn không cứu được chính loại câu nó nhắm tới. Tiền tố dài thêm làm prompt loãng mà không thêm thông tin định danh, vì nhãn Điều/khoản vốn đã có trong tiền tố của B [results/bao_cao_so_sanh.md].

**Ba cấu hình Etat_d, Etat_k, Etat_n.** Etat_k cho số cao nhất cùng Echi_s, 0,343 khớp hoàn toàn và 0,486 đủ gold, kèm số từ chối thấp nhất 5 và không có lượt cắt cụt [results/local_gpu/metrics_trich_dan.md]. Etat_d hơn B ở khớp hoàn toàn (0,314) nhưng kém ở đủ gold (0,371 so với 0,457) [results/local_gpu/metrics_trich_dan.md]; tức nó cắt bớt phần trích thừa chứ không phủ thêm gold. Etat_n không đổi gì so với B, +0,000 [-0,143; +0,171], chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Nghĩa đầy đủ của ba ký hiệu này không ghi trong các tệp nguồn được dùng: **chưa đo**. Cơ chế của chúng vì vậy cũng ghi **chưa đo**, trừ nhận xét chung rằng mọi hiệu so với B đều chưa có ý nghĩa thống kê.

**Chốt lại cho 35 câu.** Cỡ mẫu 35 cho khoảng tin cậy rộng, thấy ở Eduoi − B khớp hoàn toàn +0,000 [-0,143; +0,171] [results/local_gpu/metrics_trich_dan.md]. Bề rộng điển hình của các khoảng tin cậy trên bộ này: **chưa đo**. Vì vậy bộ `manh_con` chỉ đủ sức bác bỏ một thứ: không được tắt tầng cuối cắt ngữ nghĩa. Các hướng còn lại, kể cả Echi_s và Etat_k, chỉ là gợi ý cần đo lại trên bộ lớn hơn. Số trên kho mở rộng 212 văn bản cho bộ `manh_con`: **chưa đo**.

---

### 4.5 Theo dẫn chiếu: E3 và E3b

E3 là E2 (mở rộng lên Điều cha) cộng thêm bước theo dẫn chiếu tường minh một bước; E3b dùng nền B, không mở rộng lên Điều cha [results/local_gpu/khoi_so.md]. Hai cấu hình này được đo trên hai tập: 26 câu có dẫn chiếu (gộp `dan_chieu` và `xuyen_khoan`) và riêng 9 câu nhóm `dan_chieu` [results/local_gpu/khoi_so.md].

**Bảng 4.5.1 — 26 câu có dẫn chiếu.** Mọi số trong bảng lấy từ [results/local_gpu/khoi_so.md].

| phương pháp | n | khớp hoàn toàn | đủ gold | trả lời thiếu | đạt / từ chối / cắt cụt | − B khớp hoàn toàn [95%] |
|---|---:|---:|---:|---:|---|---|
| B | 26 | 0,538 | 0,654 | 0,346 | 23 / 3 / 0 | — |
| B+ | 26 | 0,500 | 0,538 | 0,462 | 22 / 3 / 1 | -0,038 [-0,192; +0,115] |
| E3 | 26 | 0,615 | 0,615 | 0,385 | 22 / 3 / 1 | +0,077 [-0,077; +0,269] |
| E3b | 26 | 0,462 | 0,654 | 0,346 | 23 / 3 / 0 | -0,077 [-0,192; +0,000] |

**Bảng 4.5.2 — 9 câu nhóm `dan_chieu`.** Mọi số trong bảng lấy từ [results/local_gpu/khoi_so.md].

| phương pháp | n | khớp hoàn toàn | đủ gold | trả lời thiếu | đạt / từ chối / cắt cụt | − B khớp hoàn toàn [95%] |
|---|---:|---:|---:|---:|---|---|
| B | 9 | 0,111 | 0,111 | 0,889 | 8 / 1 / 0 | — |
| B+ | 9 | 0,111 | 0,111 | 0,889 | 7 / 2 / 0 | +0,000 [+0,000; +0,000] |
| E3 | 9 | 0,222 | 0,222 | 0,778 | 7 / 2 / 0 | +0,111 [+0,000; +0,333] |
| E3b | 9 | 0,111 | 0,333 | 0,667 | 8 / 1 / 0 | +0,000 [+0,000; +0,000] |

**Bảng 4.5.3 — Lượt dẫn chiếu khi dựng ngữ cảnh cho 26 câu** (đếm số lượt, không phải số câu). Mọi số trong bảng lấy từ [results/local_gpu/khoi_so.md].

| cấu hình | theo được | không theo được | ngoài kho | bỏ vì hết ngân sách |
|---|---:|---:|---:|---:|
| E3 | 73 | 0 | 0 | 27 |
| E3b | 73 | 0 | 0 | 26 |

Chi tiết theo loại của E3: bỏ vì hết ngân sách 27, cùng văn bản theo được 37, trong Điều theo được 36 [results/local_gpu/khoi_so.md]. Chi tiết theo loại của E3b: bỏ vì hết ngân sách 26, cùng văn bản theo được 34, trong Điều theo được 39 [results/local_gpu/khoi_so.md].

Đọc kết quả. Cơ chế theo dẫn chiếu hoạt động đúng phần kỹ thuật: không lượt nào thất bại hay nằm ngoài kho, nhưng 27 lượt của E3 và 26 lượt của E3b bị bỏ vì hết ngân sách [results/local_gpu/khoi_so.md], mức ngân sách là 1.200 từ [results/bao_cao_so_sanh.md]. Trên 26 câu, E3 hơn B +0,077 [-0,077; +0,269] và E3b kém B -0,077 [-0,192; +0,000]; cả hai khoảng tin cậy đều chứa 0, nên chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md]. Trên 9 câu `dan_chieu`, E3 đạt 0,222 so với 0,111 của B, hiệu +0,111 [+0,000; +0,333], khoảng tin cậy chạm 0 nên chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md]. E3b giữ nguyên mức khớp hoàn toàn 0,111 của B nhưng đủ gold lên 0,333, tức bỏ mở rộng Điều cha giúp gom đủ gold mà vẫn trích thừa [results/local_gpu/khoi_so.md]. Trên toàn bộ 110 câu, E3 hơn E2 +0,055 [+0,009; +0,100] ở khớp hoàn toàn [results/bao_cao_so_sanh.md]; số của E3b trên 110 câu chưa đo.

---

### 4.6 Thử thêm

Phần này gom các lượt thăm dò chạy riêng trên GPU nội bộ, mỗi thử nghiệm có một cột kiểm soát chạy lại cùng lượt, cùng server [results/local_gpu/thu_them.md]. Hiệu số dùng bootstrap ghép cặp 95%, 1.000 lần, phân tầng theo nhóm câu hỏi [results/local_gpu/thu_them.md]. Mẫu là 110 câu của bộ chính [results/local_gpu/thu_them.md]. Mười bốn biến kiểm soát trùng từng ký tự với bước 1, 110/110 câu mỗi biến [results/local_gpu/thu_them.md]. Các lượt này không trộn vào bảng kết quả chính.

| thử nghiệm | biến đổi | kết luận | số kèm khoảng tin cậy |
|---|---|---|---|
| prompt P1 | thêm quy tắc cấm tự đặt số Điều | P1 nâng trích xuất của B | B: +0,064 [+0,018; +0,118] [results/local_gpu/thu_them.md] |
| E2n | gắn lại nhãn "(Điều N khoản k)" cho từng khoản trong khối mở rộng | E2n hơn E2 | +0,073 [+0,009; +0,136] [results/local_gpu/thu_them.md] |
| giới hạn ngữ cảnh 600 / 1.800 / 2.400 từ | ngân sách từ đưa vào prompt | nới ngân sách không đổi kết quả, chưa có ý nghĩa thống kê | B·2.400·8k − B·1.200·8k: −0,018 [−0,082; +0,036] [results/local_gpu/thu_them.md] |
| mô hình sinh 8B | Qwen3-8B Q4_K_M thay 4B Q4_0 | 8B không giúp, chưa có ý nghĩa thống kê với B | B·8b − B·4b: −0,055 [−0,136; +0,027] [results/local_gpu/thu_them.md] |
| seed phân chia văn bản | độ lệch điểm bắt đầu cửa sổ, 4 seed | E hơn A ở mọi seed, E không đổi theo seed | E − A tại seed 0: +0,355 [+0,264; +0,436] [results/local_gpu/thu_them.md] |
| Bloc | bỏ 4 cụm sáo khỏi chuỗi đem nhúng của B | không tác dụng lên truy hồi, chưa có ý nghĩa thống kê | hàng nghịch đảo trung bình: −0,001 [−0,005; +0,002] [results/local_gpu/thu_them.md] |

Hai thay đổi duy nhất có ý nghĩa thống kê là prompt P1 trên B và E, và E2n so với E2 [results/bao_cao_so_sanh.md]. P1 nâng E thêm +0,055 [+0,009; +0,109], còn A, C, D không đổi có ý nghĩa trên 110 câu [results/local_gpu/thu_them.md]. Cả hai thay đổi đều nằm ở cách trình bày nhãn cho mô hình sinh, không nằm ở truy hồi [results/bao_cao_so_sanh.md].

Hướng ngược lại cũng xuất hiện: mô hình 8B làm E3 xấu đi −0,118 [−0,191; −0,045] [results/local_gpu/thu_them.md]. Phân chia văn bản theo seed làm A lệch chuẩn 0,016 và đổi kết quả ở 37/110 câu, còn E giữ nguyên ở 0/110 câu [results/local_gpu/thu_them.md]. E2n vẫn chưa hơn B: −0,027 [−0,091; +0,045], chưa có ý nghĩa thống kê [results/local_gpu/thu_them.md]. Mọi lượt thử thêm trên kho mở rộng 212 văn bản: chưa đo.

---

### 4.7 Tái lập

Kiểm cài sạch chạy ngày 2026-11-03 vào thư mục trống trên máy local, theo đúng thứ tự mục 1–2 của README [results/local_gpu/kiem_cai_sach.md], [README.md]. Bản cài dùng `requirements.txt` (CPU), mã ở commit a60e33f [results/local_gpu/kiem_cai_sach.md]. Một chỗ lệch README: `python` trên PATH là bí danh Microsoft Store, phải dùng CPython 3.12.13 của uv [results/local_gpu/kiem_cai_sach.md]. README đã ghi sẵn lỗi này cùng cách sửa bằng uv [README.md].

| chốt chặn | cài sạch | bước 0 local | kỳ vọng README |
|---|---|---|---|
| `pytest -q` | 140 passed [results/local_gpu/kiem_cai_sach.md] | 140 passed, 0 failed [results/local_gpu/buoc0.md] | 140 passed [README.md] |
| `rag.kiem_chi_muc` | 17/17 [results/local_gpu/kiem_cai_sach.md] | 17/17, mã thoát 0 [results/local_gpu/buoc0.md] | 17/17 [README.md] |
| `rag.nhung --kiem` | khớp model card, lệch điểm lớn nhất 0,0000 [results/local_gpu/kiem_cai_sach.md] | chưa đo | khớp model card [README.md] |
| vân chunk so VPS | chưa đo | 20/20 tệp trùng tuyệt đối [results/local_gpu/buoc0.md] | chưa đo |

Truy hồi B trên 110 câu cho cùng ba con số ở cả ba bản cài: R@5 0,791, R@1200 từ 0,782, hàng nghịch đảo trung bình 0,579 [results/local_gpu/kiem_cai_sach.md].

| phép so | số lượt trùng | số lượt lệch |
|---|---:|---:|
| cài sạch so bản local | 280/280 điểm chung, 225/225 hiệu số [results/local_gpu/kiem_cai_sach.md] | 0, cận khoảng tin cậy lệch tối đa 0,020 [results/local_gpu/kiem_cai_sach.md] |
| cài sạch so bản VPS | 448/448 điểm chung, B 64/64 [results/local_gpu/kiem_cai_sach.md] | 9 giá trị, đều của D [results/local_gpu/kiem_cai_sach.md] |
| local GPU so bản VPS, toàn bảng | 925/952 dòng số [results/local_gpu/buoc0.md] | 27 dòng, đều dính D [results/local_gpu/buoc0.md] |

Cơ chế của phần lệch nằm gọn ở phương pháp D. Hai chunk cùng nội dung của bản cũ và bản mới trong một văn bản hoà điểm tuyệt đối; numpy trên x86 và trên ARM phá hoà khác nhau [results/local_gpu/buoc0.md]. Hệ quả là R@1 của D đổi từ 0,4091 sang 0,4182, đúng một câu trên 110 [results/local_gpu/buoc0.md]. Mọi lệch đều nhỏ hơn 0,02, và bản tái lập GPU trùng 0 dòng khác so với lần tái lập dùng chính vector VPS [results/local_gpu/buoc0.md]. Một ví dụ cụ thể: MRR của D ở cấu hình gold trùng ranh giới là 0,5009 bản cài sạch so với 0,4944 bản VPS [results/local_gpu/kiem_cai_sach.md]. Vì sao riêng bảng VPS lệch thì tệp nguồn ghi là chưa xác định [results/local_gpu/kiem_cai_sach.md].

Tầng sinh không tái lập được từng chữ giữa hai máy. Cùng 10 câu, ngữ cảnh đưa vào mô hình trùng 10/10, câu trả lời trùng từng ký tự 6/10, tập trích dẫn bóc được trùng 7/10 [results/local_gpu/buoc0.md]. Nguyên nhân là kernel CUDA khác kernel CPU ARM trên cùng tệp Q4_0, làm giải mã tham lam rẽ nhánh ở token sát nút [results/local_gpu/buoc0.md]. Trong phạm vi một máy thì sinh là tất định: chạy lại đúng 10 câu đó cho kết quả trùng tuyệt đối 10/10 [results/local_gpu/buoc0.md].

Nhúng lại toàn bộ 17 chỉ mục trên RTX 2050 mất 3.541 s, dựng chunk 718 s, truy hồi 110 câu 28 s [results/local_gpu/buoc0.md]. Nhịp sinh trên GPU là 3,8 s/câu trung bình, trung vị 3,0 s, so với trung vị 102 s/câu của VPS [results/local_gpu/buoc0.md]. Thời gian cài sạch: cài thư viện 381 s, tải mô hình 357 s, tải `docs.zip` 63 s, chạy truy hồi 47 s [results/local_gpu/kiem_cai_sach.md].

Phần tái lập trên Kaggle: chưa đo, vì thư mục `results/kaggle/` không tồn tại trên đĩa. Mọi số liên quan tới kho mở rộng 212 văn bản cũng chưa đo.

Đọc kết quả:

1. Ba chốt chặn của README cho đúng kết quả mong đợi trên một máy trống, nên quy trình cài trong README là đủ để người khác dựng lại [results/local_gpu/kiem_cai_sach.md], [README.md].
2. Tầng truy hồi tái lập được: mọi số của phương pháp B trùng tuyệt đối giữa ba bản cài [results/local_gpu/kiem_cai_sach.md].
3. Phần lệch chỉ nằm ở D, cỡ một câu trên 110 và dưới 0,02, do hoà điểm tuyệt đối chứ không do sai số vector [results/local_gpu/buoc0.md].
4. Kết luận so sánh giữa các phương pháp không bị phần lệch này làm đổi chiều, vì mọi hiệu số đều lớn hơn cỡ lệch đó; riêng tầng trích xuất giữa hai máy chỉ so được theo phân phối [results/local_gpu/buoc0.md].

---

### 4.8 Kho mở rộng 212 văn bản

Đồ án **chưa đo** truy hồi và trích xuất trên kho mở rộng 212 văn bản. Toàn bộ số liệu thực nghiệm hiện có đều chạy trên bộ 80 văn bản, seed 0 [results/local_gpu/khoi_so.md]. Con số 212 chỉ xuất hiện ở khâu chuẩn hoá dữ liệu: tiêu đề Điều vỡ khi crawl thô trên 212 văn bản ứng viên là 30/10.892 (0,28%), sau chuẩn hoá còn 0 [results/local_gpu/khoi_so.md]. Đó là chỉ số chất lượng phân chia văn bản, không phải kết quả truy hồi hay trích xuất. Kho 212 văn bản hiện mới là một tuỳ chọn của trang hỏi đáp, phải dựng riêng bằng `python -m rag.kho dung-day-du` [README.md]. Thư mục kết quả dự kiến cho mục này là `results/kaggle/`, hiện không tồn tại trên đĩa; chạy kho mở rộng và ghi tệp kết quả là việc còn lại.

---

## 5. Cơ chế, không phải chỉ số

**(a) Vì sao B thắng A ở trích dẫn nhiều hơn ở truy hồi.** B hơn A ở trích dẫn khớp hoàn toàn +0,327 [+0,236; +0,409], nhưng ở Recall@5 chỉ +0,100 [+0,027; +0,164] [results/bao_cao_so_sanh.md]. Hạng nghịch đảo trung bình hơn nhau +0,093 [+0,029; +0,151] [results/bao_cao_so_sanh.md]. Khoảng cách ở khâu trích xuất trích dẫn lớn gấp hơn ba lần khoảng cách ở truy hồi. Cơ chế nằm ở nhãn: mỗi chunk B mang tiền tố đường dẫn dạng "Điều N … Khoản k", còn chunk A là cửa sổ cắt giữa chừng [results/bao_cao_so_sanh.md]. Số Điều mô hình tự đoán, tức không có trong ngữ cảnh, là 47/115 ở A và 17/126 ở B [results/bao_cao_so_sanh.md].

Câu q120 thuộc nhóm dieu_dai, gold là 36/2024/QH15 Điều 89 khoản 6 [results/bao_cao_so_sanh.md]. Chunk đầu của A không có chữ "Điều" nào, nên A trả lời đúng nội dung mà trích "Điều 6 của 36/2024/QH15" [results/bao_cao_so_sanh.md]. Đó là lấy số khoản làm số Điều. Chunk đầu của B mang sẵn nhãn "Điều 89. Quy định chuyển tiếp > Khoản 6", nên B trích đúng "Điều 89 khoản 6" [results/bao_cao_so_sanh.md].

Ngưỡng ngữ cảnh cho kết luận tương tự. Gold vào được 1.200 từ ở 0,627 với A và 0,782 với B, hơn nhau +0,155 [+0,082; +0,227], vẫn nhỏ hơn hẳn +0,327 của trích dẫn [results/bao_cao_so_sanh.md]. Câu q058 thuộc nhóm xuyen_khoan, gold là 100/2015/QH13 Điều 313 khoản 1 và khoản 5 [results/bao_cao_so_sanh.md]. Ngữ cảnh của A chỉ là danh sách điểm không nhãn, nên A trích sang bộ luật cũ "Điều 240 khoản 1 của 15/1999/QH10" [results/bao_cao_so_sanh.md]. B trích Điều 313 khoản 1, 2, 3 và khoản 5 của 100/2015/QH13 [results/bao_cao_so_sanh.md]. Ở nhóm dieu_dai, A không đúng câu nào, 0,000 so với 0,737 của B [results/bao_cao_so_sanh.md].

**(b) Vì sao B+ và E2 kém B.** Hai biến thể này mở rộng khối truy hồi lên cả Điều cha, và cùng tụt −0,100 [−0,173; −0,018] so với B ở khớp hoàn toàn [results/bao_cao_so_sanh.md]. Nguyên nhân không nằm ở truy hồi: Recall@5 của E2 bằng B, đều 0,791 [results/bao_cao_so_sanh.md]. Sau khi mở rộng, nhãn "Điều N" chỉ còn đứng ở đầu khối, còn các khoản bên trong thì trần trụi [results/bao_cao_so_sanh.md]. Khối dài chiếm hết ngân sách nên ngữ cảnh chỉ còn một đến hai khối, và mô hình gán khoản sang Điều khác [results/local_gpu/phan_tich_loi.md]. Thùng "dẫn nhầm Điều" là 4 câu ở B nhưng 10 câu ở E2 [results/local_gpu/phan_tich_loi.md]. Trong 10 câu B đúng mà E2 sai, 9 câu là dẫn nhầm Điều [results/bao_cao_so_sanh.md].

Câu q039 thuộc nhóm don_gian, gold là Điều 46 khoản 3, và E2 trích thành "Điều 3 khoản 3" [results/bao_cao_so_sanh.md] [results/local_gpu/thu_them.md]. Biến thể E2n gắn lại nhãn "(Điều N khoản k)" cho từng khoản trong khối đã mở rộng [results/local_gpu/thu_them.md]. E2n hơn E2 +0,073 [+0,009; +0,136] và cứu 8/10 câu nói trên, trong đó có q039 và q120 [results/local_gpu/thu_them.md]. Ở nhóm dieu_dai, E2n nâng từ 0,316 lên 0,684 [results/bao_cao_so_sanh.md]. Vì chỉ cách trình bày nhãn thay đổi, cơ chế được xác nhận là nhãn trong ngữ cảnh, không phải độ dài khối. E2n vẫn chưa hơn B: −0,027 [−0,091; +0,045], chưa có ý nghĩa thống kê [results/local_gpu/thu_them.md].

**(c) Vì sao lặp câu dẫn làm hại.** Thành phần bù câu dẫn của E chép câu dẫn của Điều và của khoản xuống các chunk con bên dưới [results/nhat_ky_sua_loi.md]. Phép lặp này làm phình ngữ cảnh và đẩy câu trả lời chạm trần 384 token, tức bị cắt cụt [results/nhat_ky_sua_loi.md]. Câu mc031 bị cắt cụt ở đúng năm cấu hình bật chép câu dẫn khoản: Eduoi, Etren, Etat_d, Etat_n, Etat_s [results/local_gpu/chi_tiet_cau.jsonl]. Năm cấu hình tắt chép câu dẫn khoản đều không bị cắt cụt: B, Etat_k, Echi_s, B+, E2 [results/local_gpu/chi_tiet_cau.jsonl] [results/nhat_ky_sua_loi.md]. Cấu hình tắt chép câu dẫn Điều (Etat_d) vẫn bị cắt cụt, nên thủ phạm là câu dẫn khoản chứ không phải câu dẫn Điều [results/nhat_ky_sua_loi.md]. Lượt bị cắt cụt cho câu trả lời rỗng, tức câu trả lời không hợp lệ, và vẫn nằm trong mẫu số [results/bao_cao_so_sanh.md].

Hệ quả hiện ra ở số. Trên 35 câu chunk con, số lượt cắt cụt là 2 với Etat_s, 1 với Eduoi, 0 với Echi_s và 0 với Etat_k [results/local_gpu/khoi_so.md]. Trên 15 câu thuộc tập mất câu dẫn, B đạt 0,400 còn Eduoi và Etren chỉ 0,267 [results/local_gpu/metrics_trich_dan.md]. Nghĩa là bù câu dẫn không cứu được chính tập câu nó nhắm tới. Cấu hình Echi_s, bỏ hẳn bù câu dẫn, đạt 0,400 trên tập đó và 0,343 trên cả 35 câu, cao nhất trong các cấu hình, còn E đầy đủ chỉ 0,286 [results/local_gpu/metrics_trich_dan.md]. Hiệu Echi_s − B là +0,057 [−0,057; +0,200], chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md].

Vấn đề gốc có thật: 2.013/12.718 chunk B, tức 15,8%, mất câu dẫn phần thân [results/local_gpu/khoi_so.md]. Nhưng cách chữa bằng lặp lại câu dẫn xuống mọi chunk con gây hại nhiều hơn lợi.

**(d) Vì sao dan_chieu và khong_co_dieu không chữa được bằng cách phân chia văn bản.** Nhóm dan_chieu có 9 câu; A đạt 0,333 còn B chỉ 0,111 [results/bao_cao_so_sanh.md]. Hiệu −0,222 [−0,556; +0,000] chứa 0, nên chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Recall@5 của A và B ở nhóm này bằng nhau, đều 0,333, nên nút thắt không nằm ở truy hồi [results/bao_cao_so_sanh.md]. Câu q090 cần cả Điều 248 khoản 2 là nguồn dẫn chiếu lẫn Điều 132 khoản 2 là đích, nhưng B chỉ trích đích [results/bao_cao_so_sanh.md]. Hai tệp mô tả q090 khác nhau: một tệp xếp nó vào thùng truy hồi hụt với độ phủ gold trong 50 ứng viên 0,00 [results/local_gpu/phan_tich_loi.md], tệp kia ghi Điều 248 nằm ở khối #3 trong ngữ cảnh của B [results/bao_cao_so_sanh.md]. Theo cách nào thì lỗi cũng là câu trả lời phải nêu đủ cả nguồn lẫn đích, không phải chỗ cắt chunk [results/bao_cao_so_sanh.md].

Ba câu sai thuộc thùng "có mà không dẫn" ở nhóm dan_chieu là 3/3 với cả B và E2 [results/local_gpu/phan_tich_loi.md]. Tức chunk gold đã nằm trong ngữ cảnh mà mô hình vẫn không trích đủ. Cách chữa có tác dụng là nối dẫn chiếu, không phải cắt lại: E3 theo dẫn chiếu một bước nâng nhóm này lên 0,222 [results/bao_cao_so_sanh.md]. E3 theo được 73 lượt dẫn chiếu nhưng phải bỏ 27 lượt vì hết ngân sách 1.200 từ [results/bao_cao_so_sanh.md]. Hiệu E3 − B trên 9 câu là +0,111 [+0,000; +0,333], khoảng tin cậy chạm 0, chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md].

Nhóm khong_co_dieu có 15 câu; hai tệp nguồn ghi khác nhau về E3, một bên ghi cả tám phương pháp đều 0,000 [results/bao_cao_so_sanh.md], bên kia ghi E3 đạt 0,067 [results/local_gpu/metrics_trich_dan.md]. Văn bản ở đây là thông báo, chỉ thị, vốn không chia Điều, nên không cách phân chia văn bản nào tạo ra được nhãn Điều [results/bao_cao_so_sanh.md]. Mô hình vẫn bịa số Điều, ví dụ q139 trích "Điều 5 khoản 2 của 05/TB-VPCP" [results/bao_cao_so_sanh.md]. Với B, 15 trong 15 Điều được trích ở nhóm này là Điều tự đoán [results/bao_cao_so_sanh.md]. Thùng "bịa Điều cho văn bản không chia Điều" có 13 câu ở B và 12 câu ở E2 [results/local_gpu/phan_tich_loi.md]. Lỗi nằm ở prompt: thêm quy tắc P1 thì C, B, B+, E, E2 lên 0,133 và E3 lên 0,200, vẫn thấp [results/bao_cao_so_sanh.md].

Hai cải tiến duy nhất có ý nghĩa thống kê là P1 trên B và E, và E2n so với E2 [results/bao_cao_so_sanh.md]. Cả hai đều sửa cách trình bày nhãn cho mô hình sinh, không sửa truy hồi [results/bao_cao_so_sanh.md]. Bốn cơ chế trên chưa đo trên kho mở rộng 212 văn bản và chưa đo trên lượt Kaggle.

---

## 6. Phương án đã cân nhắc và lý do chọn

Mục này liệt kê các lựa chọn thiết kế mà đồ án đã cân nhắc rồi chốt, kèm phương án thay thế bị loại. Mỗi dòng ghi lý do chọn và hệ quả đo được trên bộ số chính.

| Lựa chọn | Phương án thay thế | Lý do | Hệ quả |
|---|---|---|---|
| Đếm theo **từ** cho mọi tham số phân chia văn bản | Đếm theo ký tự hoặc theo token | Cửa sổ A 300 từ [docs/do-an.md], ngưỡng tách của B 350 từ [docs/do-an.md] và ngân sách ngữ cảnh 1.200 từ [results/local_gpu/metrics_truy_hoi.md] dùng chung một đơn vị, nên so được giữa các nhánh. Số từ tính trên phần nội dung, không tính tiền tố [results/local_gpu/khoi_so.md] | Thống kê chunk báo theo từ: trung vị 300 từ ở A và 97 từ ở B [results/local_gpu/khoi_so.md]. Ký tự chỉ dùng cho chỉ số *ký tự mất*, bằng 0 ở cả sáu bộ chunk [results/local_gpu/khoi_so.md] |
| Ngân sách ngữ cảnh **1.200 từ** [results/local_gpu/metrics_truy_hoi.md] | Lấy k chunk đầu cố định | Chunk B có trung vị 97 từ so với 300 từ của A [results/local_gpu/khoi_so.md], nên cùng một k sẽ cho lượng ngữ cảnh rất khác nhau giữa hai phương pháp | Đo được Recall@1200 từ: A 0,627 và B 0,782, hiệu +0,155 [+0,082; +0,227] [results/bao_cao_so_sanh.md]. Đổi ngân sách 600 / 1.800 / 2.400 từ không đổi có ý nghĩa: B·2.400 − B·1.200 = −0,018 [−0,082; +0,036], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md] |
| Baseline A **không chồng lấn** | Cửa sổ có chồng lấn ngay trong baseline | Tách ảnh hưởng của chồng lấn thành một phương pháp riêng là cửa sổ trượt C [results/bao_cao_so_sanh.md] | C có 5.640 chunk so với 5.172 của A [results/local_gpu/khoi_so.md]. C truy hồi gần bằng B: B − C R@5 +0,036 [−0,027; +0,100], chưa có ý nghĩa thống kê; nhưng B hơn C ở trích dẫn +0,364 [+0,264; +0,455] [results/bao_cao_so_sanh.md] |
| **Ngưỡng 350 từ** [docs/do-an.md] mới tách tiếp Điều/khoản | Tách mọi Điều/khoản xuống tầng dưới, hoặc không đặt ngưỡng | Giữ trọn một đơn vị pháp lý trong một chunk khi đơn vị đó còn đủ ngắn [docs/do-an.md] | B còn 16 chunk vượt trần 350 từ, chunk dài nhất 372 từ; đồng thời 2.781 chunk dưới sàn 50 từ trên tổng 12.718 [results/local_gpu/khoi_so.md] |
| **Bootstrap ghép cặp phân tầng**, 1.000 lần, 95% [results/bao_cao_so_sanh.md] | Kiểm định t, hoặc so điểm trần không kèm khoảng tin cậy | Cả 110 câu chạy qua mọi phương pháp nên ghép cặp được; phân tầng theo năm nhóm câu hỏi 50 / 19 / 17 / 15 / 9 [results/local_gpu/khoi_so.md] | Mọi hiệu số đều có hai đầu khoảng tin cậy, nên các hiệu nhỏ bị chặn lại: `dan_chieu` B − A = −0,222 [−0,556; +0,000], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. E − B = +0,027 [−0,009; +0,073] cũng chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md] |
| Chấm trích dẫn ở **mức Điều, hai tiêu chí** | Một tiêu chí duy nhất, phạt cả trích thừa lẫn trích thiếu | Một tiêu chí gộp không tách được lỗi thiếu khỏi lỗi thừa, nên thêm tiêu chí phụ *đủ gold* bên cạnh tiêu chí chính *khớp hoàn toàn* [results/nhat_ky_sua_loi.md] | B đạt 0,536 khớp hoàn toàn và 0,645 đủ gold [results/bao_cao_so_sanh.md]. Chênh hai tiêu chí lớn nhất ở `xuyen_khoan`: 0,765 so với 0,941 [results/bao_cao_so_sanh.md]. Việc áp bảng cặp tương đương ở tầng trích xuất làm đổi 7 lượt ở bộ chính, đều 0 → 1, không lượt nào 1 → 0 [results/nhat_ky_sua_loi.md] |
| **Regex trích xuất trích dẫn**, kiểm bằng **120 nhãn tay** [results/kiem_regex_trich_dan.md] | Dùng mô hình sinh làm giám khảo, hoặc chấm tay toàn bộ | Giám khảo Qwen3-4B không đáng tin ở mức kết luận nhị phân: trong ba ca soi lại, hai ca trường kết luận mâu thuẫn với chính phần lý do nó sinh ra [results/nhat_ky_sua_loi.md] | Độ khớp với nhãn tay 0,825 [0,747; 0,883] sau khi sửa bộ trích xuất, so với 0,717 [0,630; 0,790] trước khi sửa [results/kiem_regex_trich_dan.md]. Mọi con số trích dẫn vì vậy mang sai số đo riêng [results/bao_cao_so_sanh.md] |
| **Nhiệt độ 0**, giải mã tham lam, seed 42 [docs/do-an.md] | Lấy mẫu ở nhiệt độ dương rồi lấy trung bình nhiều lần | Khoá tầng sinh để chạy lại ra đúng kết quả cũ, cùng với 1 slot và tắt cache prompt [docs/do-an.md] | Trên GPU, sinh là tất định: chạy lại đúng 10 câu cho trùng tuyệt đối 10/10 [results/local_gpu/buoc0.md]. Nhưng giữa VPS và GPU, câu trả lời chỉ trùng từng ký tự 6/10 và tập trích dẫn trùng 7/10 [results/local_gpu/buoc0.md] |
| **Không rerank** sau truy hồi | Thêm một tầng xếp hạng lại trên 50 ứng viên [results/local_gpu/metrics_truy_hoi.md], theo đề xuất E3 + rerank | Đề xuất này đã bị bỏ khi duyệt ngày 30/10 [results/local_gpu/phan_tich_loi.md]; giữ biến duy nhất thay đổi là cách phân chia văn bản [docs/do-an.md] | Số truy hồi là của một tầng duy nhất: B đạt R@5 0,791 và hạng nghịch đảo trung bình 0,579 [results/local_gpu/khoi_so.md]. Mức lợi mà rerank có thể mang lại: chưa đo |
| **Không tinh chỉnh mô hình nhúng** | Tinh chỉnh `halong_embedding` trên văn bản quy phạm pháp luật | Mô hình nhúng ghim revision `b5777603`, giữ nguyên qua mọi nhánh để biến duy nhất là cách phân chia văn bản [docs/do-an.md] | Mức lợi của tinh chỉnh: chưa đo. Can thiệp duy nhất thử trên chuỗi đem nhúng là bỏ cụm sáo (Bloc): R@5 +0,000 và hạng nghịch đảo trung bình −0,001 [−0,005; +0,002], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md] |

Cơ chế đứng sau các lựa chọn trên là một: nhãn Điều và khoản phải đi cùng chunk tới bước sinh. Ngưỡng 350 từ giữ đơn vị pháp lý nguyên khối, còn tiền tố phân cấp gắn nhãn vào từng chunk con. Ngân sách tính theo từ giữ cho hai nhánh nhận lượng ngữ cảnh ngang nhau, nên chênh lệch đọc được là chênh lệch của cách phân chia văn bản. Việc khoá nhiệt độ 0, không rerank và không tinh chỉnh mô hình nhúng giữ các tầng còn lại cố định. Đổi lại, đồ án không trả lời được các tầng đó đóng góp bao nhiêu.

Hai quyết định về đo lường cũng theo hướng đó. Bộ trích xuất bằng regex được kiểm bằng nhãn tay nên sai số của nó là một con số công bố được, thay vì một giám khảo tự mâu thuẫn. Bootstrap ghép cặp phân tầng buộc mọi hiệu số phải kèm hai đầu khoảng tin cậy, nên các hiệu nhỏ không bị đọc thành kết luận.

---

## 7. Hạn chế

Mục này nêu trước các giới hạn của đồ án, kèm số liệu, để hội đồng soi đúng chỗ.

- **Kho nhỏ, chỉ 80 văn bản.** Sáu bộ chunk của tám phương pháp đều dựng trên 80 văn bản, seed 0 [results/local_gpu/khoi_so.md]. Tập chính 110 câu cũng nằm trong đúng 80 văn bản đó [results/bao_cao_so_sanh.md]. Kho mở rộng 212 văn bản: chưa đo — con số 212 trong khối số chỉ là số văn bản ứng viên ở khâu chuẩn hoá tiêu đề Điều [results/local_gpu/khoi_so.md].

- **Cỡ mẫu nhóm nhỏ.** Các nhóm có 19 câu `dieu_dai`, 17 câu `xuyen_khoan`, 15 câu `khong_co_dieu` và 9 câu `dan_chieu`; bộ `manh_con` 35 câu [results/local_gpu/khoi_so.md]. Khoảng tin cậy vì thế rộng: B − A ở nhóm `dan_chieu` là −0,222 [−0,556; +0,000], chưa có ý nghĩa thống kê [results/local_gpu/metrics_trich_dan.md]. Báo cáo so sánh tự giới hạn: mọi kết luận theo nhóm, trừ `dieu_dai` và `xuyen_khoan`, chỉ nên coi là gợi ý [results/bao_cao_so_sanh.md].

- **Bộ câu hỏi do mô hình nháp rồi duyệt tay.** Bộ kiểm tra tự động dùng chính Qwen3-4B làm giám khảo cho nhóm `xuyen_khoan`, và 3 câu bị gắn cờ sai [results/nhat_ky_sua_loi.md]. Hai câu có lập luận ngược với kết luận, một câu kết luận sai sự thật; phải ghi đè cờ cho q065 và q067 [results/nhat_ky_sua_loi.md]. Nguyên tắc chốt lại là cờ tự động không bao giờ tự xoá câu, người duyệt phải đọc trường `ly_do` [results/nhat_ky_sua_loi.md].

- **Bộ trích xuất trích dẫn chỉ khớp 0,825.** Chấm trên 120 nhãn tay, độ khớp 0,825, Wilson 95% [0,747; 0,883] [results/kiem_regex_trich_dan.md]. Bản regex cũ chỉ đạt 0,717 [0,630; 0,790] [results/kiem_regex_trich_dan.md]. Mọi con số trích dẫn trong quyển mang sẵn sai số đo này [results/local_gpu/metrics_trich_dan.md].

- **Chỉ một mô hình sinh, cỡ 4B.** Toàn bộ lượt chạy dùng Qwen3-4B-Instruct-2507 Q4_0, nhiệt độ 0, 384 token [results/local_gpu/metrics_trich_dan.md]. Thử 8B không giúp: B·8b − B·4b = −0,055 [−0,136; +0,027], chưa có ý nghĩa thống kê; E3·8b − E3·4b = −0,118 [−0,191; −0,045] [results/bao_cao_so_sanh.md]. Bản 8B chỉ chạy 12/37 lớp trên GPU, 17,5 s/câu, nên không phải phép so công bằng về tài nguyên [results/bao_cao_so_sanh.md].

- **Dẫn chiếu chéo chưa xử lý xong.** Nhóm `dan_chieu` chỉ đạt 0,111 với B và 0,222 với E3 [results/bao_cao_so_sanh.md]. Trên 26 câu có dẫn chiếu, E3 theo được 73 lượt và bỏ 27 lượt vì hết ngân sách 1.200 từ [results/local_gpu/khoi_so.md]. E3 cũng mới theo dẫn chiếu tường minh một bước, không theo nhiều bước [results/local_gpu/khoi_so.md].

- **Nhiều phiên bản của cùng văn bản.** Tập phiên bản có 11 câu, tập nhiễu bản cũ có 9 câu [results/local_gpu/khoi_so.md]. Với B, chunk bản cũ lọt top-5 ở 9/11 câu tập phiên bản và 8/9 câu tập nhiễu [results/local_gpu/khoi_so.md]. Khớp hoàn toàn ở tập phiên bản chỉ 0,364 với B, so với 0,536 trên 110 câu [results/local_gpu/metrics_trich_dan.md].

- **Gold trung lập của nhóm `xuyen_khoan` khó dựng.** Từ 100 cặp khoản quy tắc–ngoại lệ có dẫn chiếu tường minh, bộ lọc còn 72, rồi 54, rồi 51, rồi 4 ứng viên [results/loi_phan_doan.md]. Trong 4 ứng viên đó, 1 bị giám khảo loại và 3 không có chỗ đặt span, nên chỉ dựng được 2/3 câu bù [results/loi_phan_doan.md]. Chỉ tiêu gold trung lập của nhóm phải hạ từ 6 xuống 5 [results/loi_phan_doan.md].

- **Mọi con số là so sánh trên một pipeline duy nhất.** Cấu hình bị khoá chung: ngân sách 1.200 từ, 50 ứng viên, 384 token, nhiệt độ 0, cùng prompt [results/local_gpu/metrics_trich_dan.md]. Mô hình nhúng cố định là `halong_embedding` 768 chiều, chạy trên RTX 2050 [results/local_gpu/buoc0.md]. Vì vậy 0,536 của B hay 0,209 của A là điểm so sánh giữa các cách phân chia văn bản, không phải chất lượng tuyệt đối của hệ hỏi đáp pháp luật [results/local_gpu/metrics_trich_dan.md].

---

## 8. Phản biện

---

### 8.1 Về thiết kế thực nghiệm

**Hỏi:** Sao chỉ 80 văn bản? Kho đó có đủ để kết luận về văn bản quy phạm pháp luật không?

**Đáp:** Kho chính của đồ án là 80 văn bản [results/local_gpu/khoi_so.md], từ đó dựng 12.718 chunk cho B và 5.172 chunk cho A [results/local_gpu/khoi_so.md]. Bộ đánh giá gắn với kho này là 110 câu, chia năm nhóm [results/local_gpu/khoi_so.md]. Kho đầy đủ 212 văn bản chỉ phục vụ phần hỏi đáp trên web và phải dựng riêng [README.md]; số liệu đánh giá trên kho đó chưa đo. Số liệu bất lợi: với cỡ mẫu này, nhóm `dan_chieu` chỉ 9 câu và hiệu B − A là −0,222 [−0,556; +0,000], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Đồ án đã ghi nhận ở mục "Còn yếu ở đâu", rằng mọi kết luận theo nhóm, trừ `dieu_dai` và `xuyen_khoan`, chỉ nên coi là gợi ý [results/bao_cao_so_sanh.md].

**Hỏi:** Gold dựng theo Điều thì B thắng là đương nhiên?

**Đáp:** Đây là nguy cơ thật nên đồ án tách riêng tập gold trung lập: 34/110 câu có khoảng gold không trùng ranh giới chunk nào của B [results/local_gpu/khoi_so.md]. Trên tập này B vẫn hơn A ở trích xuất trích dẫn: +0,441 [+0,324; +0,559] khớp hoàn toàn và +0,500 [+0,382; +0,618] đủ gold [results/bao_cao_so_sanh.md]. Số liệu bất lợi: cũng trên tập này, hiệu truy hồi R@5 là +0,118 [+0,000; +0,235], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Đồ án ghi thẳng con số đó ở mục 1, cạnh +0,092 [+0,013; +0,171] của 76 câu gold trùng ranh giới [results/bao_cao_so_sanh.md]. Một điểm bất lợi nữa: dựng gold trung lập cho nhóm xuyên khoản gần như không làm được, từ 100 cặp ứng viên lọc còn 4, chỉ dựng được 2/3 câu bù, phải hạ chỉ tiêu từ 6 xuống 5 [results/loi_phan_doan.md].

**Hỏi:** Vì sao không dùng rerank? Một tầng xếp hạng lại có thể xoá hết khoảng cách giữa các cách phân chia văn bản.

**Đáp:** Thiết kế khoá mọi thứ trừ cách phân chia văn bản: mô hình nhúng, cách truy hồi, k, mô hình sinh và prompt giữ nguyên [docs/do-an.md]. Đề xuất "E3 + rerank" đã được cân nhắc rồi bị bỏ ở buổi duyệt 30/10 [results/local_gpu/phan_tich_loi.md]. Lý do bằng số: với B, gold vào được 50 ứng viên ở 0,945 số câu [results/local_gpu/thu_them.md], thùng truy hồi hụt chỉ 3 câu và thùng ngoài ngân sách 12 câu, trong khi thùng dẫn sai lên tới 30 câu [results/local_gpu/phan_tich_loi.md]. Rerank chỉ xếp lại trong 50 ứng viên nên không chạm được thùng lớn nhất. Thử nghiệm duy nhất đụng vào tầng truy hồi, Bloc, cho R@5 +0,000 và hạng nghịch đảo trung bình −0,001 [−0,005; +0,002], chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md]. Tác dụng thật của rerank thì chưa đo, đây là giới hạn của đồ án chứ không phải kết luận.

**Hỏi:** Mô hình 4B có đại diện không? Mô hình lớn hơn liệu có xoá khoảng cách giữa các phương pháp?

**Đáp:** Đồ án đã chạy đủ 110 câu với mô hình 8B Q4_K_M cho B và E3 [results/local_gpu/thu_them.md]. Kết quả: B·8b − B·4b = −0,055 [−0,136; +0,027], tức chưa có ý nghĩa thống kê, còn E3·8b − E3·4b = −0,118 [−0,191; −0,045] [results/local_gpu/khoi_so.md]. Đối chứng lượng tử 4B Q4_K_M cho B +0,009 [−0,045; +0,064], chưa có ý nghĩa thống kê, và E3 −0,064 [−0,118; −0,018] [results/local_gpu/khoi_so.md]. Số liệu bất lợi, nói thẳng: 8B chỉ chạy 12/37 lớp trên GPU, 17,5 s/câu, nên không phải so sánh ngang điều kiện phần cứng [results/local_gpu/khoi_so.md]. Bất lợi thứ hai: lượt 8B chỉ chạy cho B và E3, nên thứ hạng A so với B trên mô hình lớn hơn chưa đo; mọi mô hình đều thuộc họ Qwen3, họ khác cũng chưa đo. Điều kiện đó đã được ghi rõ trong phần mô tả thử nghiệm [results/local_gpu/thu_them.md].

**Hỏi:** Vì sao A không chồng lấn? Cửa sổ chồng lấn có thể đã đủ để cứu phần ngữ cảnh bị cắt.

**Đáp:** Đồ án không chỉ có A: C chính là cửa sổ trượt, tức bản có chồng lấn, và được chạy đủ cả bốn chỉ số [results/bao_cao_so_sanh.md]. C cho 5.640 chunk, trung vị 281 từ [results/local_gpu/khoi_so.md], và truy hồi R@5 0,755 so với 0,691 của A [results/local_gpu/khoi_so.md]. Nghĩa là chồng lấn có cứu được một phần ở khâu truy hồi. Số liệu bất lợi: B − C ở R@5 chỉ +0,036 [−0,027; +0,100] và hạng nghịch đảo trung bình +0,015 [−0,050; +0,084], đều chưa có ý nghĩa thống kê [results/local_gpu/khoi_so.md]. Khoảng cách thật nằm ở trích xuất trích dẫn, B − C = +0,364 [+0,264; +0,455] [results/bao_cao_so_sanh.md], và đồ án đã ghi mục riêng "B không thắng ở đâu" cho chỗ truy hồi này [results/bao_cao_so_sanh.md].

**Hỏi:** Vì sao ngưỡng 350 từ? Con số này có được chọn theo số liệu không?

**Đáp:** 350 từ là trần tách chunk con của B: Điều hoặc khoản vượt trần mới bị tách tiếp [docs/do-an.md]. Trần đó dùng chung cho cả bốn phương pháp để so sánh trên cùng ràng buộc độ dài, kèm sàn 50 từ [results/local_gpu/khoi_so.md]. Đo trên kho thật: B còn 16 chunk vượt trần, dài nhất 372 từ, còn D có 205 chunk vượt trần, dài nhất 385 từ [results/local_gpu/khoi_so.md]. Số liệu bất lợi: B có 2.781/12.718 chunk dưới sàn 50 từ [results/local_gpu/khoi_so.md], nên trần không xử lý được phía chunk quá ngắn. Bất lợi thứ hai, nói thẳng: các ngưỡng khác như 300 hay 400 từ chưa đo, đồ án chỉ quét ngân sách ngữ cảnh và thấy B·2400 − B·1200 = −0,018 [−0,082; +0,036], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md].

**Hỏi:** Vì sao dùng nhiệt độ 0 và chỉ sinh một lần cho mỗi câu?

**Đáp:** Cấu hình sinh ghim nhiệt độ 0, seed 42, một slot và tắt cache prompt [docs/do-an.md], với n_ctx 4096 và trần 384 token [results/local_gpu/buoc0.md]. Nhờ đó sinh là tất định trên GPU: chạy lại đúng 10 câu cho kết quả trùng tuyệt đối 10/10 [results/local_gpu/buoc0.md]. Vì sinh không còn phương sai, mọi dao động còn lại đến từ phân chia văn bản: đổi seed, A đổi kết quả 37/110 câu với độ lệch chuẩn 0,016, còn E không đổi câu nào [results/bao_cao_so_sanh.md]. Số liệu bất lợi: tính tất định chỉ đúng trong cùng một máy. Cùng tệp mô hình, ngữ cảnh trùng VPS 10/10 nhưng câu trả lời chỉ trùng từng ký tự 6/10 và tập trích dẫn trùng 7/10 [results/local_gpu/buoc0.md]. Đồ án ghi nhận ngay ở bước 0 rằng tầng trích dẫn local không so từng câu được với VPS, chỉ so được theo phân phối [results/local_gpu/buoc0.md]; ảnh hưởng của nhiệt độ lớn hơn 0 thì chưa đo.

---

### 8.2 Về số liệu

**Hỏi:** Regex trích dẫn chỉ khớp 0,825 thì tin số được không?

**Đáp:** Bộ bóc trích dẫn khớp 0,825 [0,747; 0,883] trên 120 nhãn tay [results/kiem_regex_trich_dan.md]. Sai số này gần như không thiên vị: 21 dòng lỗi chia ra A 8, B 6, B+ 7 [results/kiem_regex_trich_dan.md]. Phần còn sót chủ yếu là điểm và khoản viết bằng chữ, 14/21 dòng lỗi [results/kiem_regex_trich_dan.md]. Hiệu B − A về trích dẫn khớp hoàn toàn là +0,327 [+0,236; +0,409] [results/bao_cao_so_sanh.md], lớn hơn nhiều so với mức nhiễu đo. Bản regex cũ chỉ khớp 0,717 [0,630; 0,790], đã sửa rồi chấm lại hai vòng trên cùng 120 dòng [results/kiem_regex_trich_dan.md]. Nói thẳng điểm yếu: đồ án **chưa đo** mức ảnh hưởng định lượng của sai số 0,825 lên chính các hiệu số, và cũng **chưa đo** độ đồng thuận giữa hai người gán nhãn.

**Hỏi:** Kết quả có tái lập được không?

**Đáp:** Cài sạch vào thư mục trống cho 140 test thoát 0 và chỉ mục khớp 17/17 [results/local_gpu/kiem_cai_sach.md]. Truy hồi B 110 câu trùng tuyệt đối ở cả ba bộ: R@5 0,791, R@1200 từ 0,782, hạng nghịch đảo trung bình 0,579 [results/local_gpu/kiem_cai_sach.md]. Bộ chunk dựng lại trùng tuyệt đối 20/20 tệp so với bản cũ [results/local_gpu/buoc0.md]. Điểm phải nói thẳng: tầng sinh không trùng từng ký tự giữa hai máy, 10 câu thử cho ngữ cảnh trùng 10/10 nhưng câu trả lời chỉ trùng 6/10 [results/local_gpu/buoc0.md]. Trên chính máy local, sinh là tất định, chạy lại đúng 10 câu đó trùng 10/10 [results/local_gpu/buoc0.md]. Cách tải dữ liệu và cài đặt ghi ở [README.md].

**Hỏi:** Nhóm dẫn chiếu thua A thì giải thích sao?

**Đáp:** Nhóm `dan_chieu` có 9 câu, A đạt 0,333 và B đạt 0,111 [results/local_gpu/khoi_so.md]. Hiệu là −0,222 [−0,556; +0,000], khoảng tin cậy chứa 0 nên **chưa có ý nghĩa thống kê** [results/bao_cao_so_sanh.md]. Truy hồi hai bên ngang nhau, R@5 đều 0,333 [results/local_gpu/khoi_so.md], nên chênh lệch không đến từ cách phân chia văn bản. Phân tích lỗi của B ở nhóm này cho T1 2 câu, T2 3 câu, T3 3 câu, T4 0 câu [results/local_gpu/phan_tich_loi.md]. Lỗi nằm ở chỗ câu trả lời phải nêu đủ cả nguồn lẫn đích của dẫn chiếu, ví dụ q090 và q093 [results/bao_cao_so_sanh.md]. E3 đi theo dẫn chiếu một bước nâng nhóm này lên 0,222, hiệu so B là +0,111 [+0,000; +0,333], vẫn **chưa có ý nghĩa thống kê** [results/local_gpu/khoi_so.md].

**Hỏi:** Cỡ mẫu 110 câu và các nhóm 9–19 câu có đủ để kết luận không?

**Đáp:** Bộ chính là 110 câu, chia 50 / 19 / 17 / 15 / 9 theo năm nhóm [results/local_gpu/khoi_so.md]; tập manh_con có 35 câu [results/local_gpu/khoi_so.md]. Kết luận chính vẫn vững: B − A khớp hoàn toàn +0,327 [+0,236; +0,409] [results/bao_cao_so_sanh.md]. Hai nhóm nhỏ hơn vẫn không chứa 0: dieu_dai +0,737 [+0,526; +0,895] và xuyen_khoan +0,588 [+0,353; +0,824] [results/local_gpu/khoi_so.md]. Ngược lại, trên 34 câu gold trung lập, hiệu R@5 là +0,118 [+0,000; +0,235], **chưa có ý nghĩa thống kê**, trong khi trích dẫn vẫn đạt +0,441 [+0,324; +0,559] [results/bao_cao_so_sanh.md]. Vì vậy mọi kết luận theo nhóm, trừ dieu_dai và xuyen_khoan, chỉ nên coi là gợi ý [results/bao_cao_so_sanh.md]. Kho mở rộng 212 văn bản: **chưa đo**.

**Hỏi:** Bootstrap có dùng đúng không?

**Đáp:** Mọi hiệu số dùng bootstrap ghép cặp 95%, 1.000 lần, phân tầng theo nhóm câu hỏi [results/bao_cao_so_sanh.md]. Ghép cặp là đúng vì tám phương pháp chạy trên cùng 110 câu, cùng lời nhắc, cùng ngân sách 1.200 từ [results/local_gpu/metrics_truy_hoi.md]. Phân tầng giữ nguyên tỉ lệ 50 / 19 / 17 / 15 / 9 giữa các lần rút mẫu [results/local_gpu/khoi_so.md]. Dấu hiệu cài đặt chạy đúng: khi hai cấu hình trùng từng câu, khoảng tin cậy thu về +0,000 [+0,000; +0,000], tức **chưa có ý nghĩa thống kê**, ví dụ B+ − B ở R@5 [results/local_gpu/metrics_truy_hoi.md]. Mỗi thử nghiệm bước 4 còn có một kiểm soát chạy lại cùng lượt, không lấy số bước 1 ra so [results/local_gpu/thu_them.md]. Hai hạn chế nói thẳng: 1.000 lần lặp là mức thấp cho hai đuôi phân phối, và đồ án **chưa đo** hiệu chỉnh so sánh bội cho hàng chục hiệu số báo song song.

**Hỏi:** Vì sao dùng hai tiêu chí chấm trích dẫn, và cắt cụt có làm lệch không?

**Đáp:** Hai tiêu chí là khớp hoàn toàn (chính, không cho trích thừa) và đủ gold (phụ, cho phép thừa) [results/local_gpu/metrics_trich_dan.md]. Nếu chỉ báo một tiêu chí thì không thấy phần dẫn thừa: B có 12 câu đủ gold mà không khớp hoàn toàn, A chỉ có 5 [results/local_gpu/metrics_trich_dan.md]. Hai tiêu chí cho cùng chiều kết luận, B − A là +0,327 [+0,236; +0,409] và +0,391 [+0,300; +0,473] [results/bao_cao_so_sanh.md]. Lượt cắt cụt và lượt cho câu trả lời không hợp lệ đều nằm trong mẫu số, tính là sai [results/local_gpu/metrics_trich_dan.md]. Mức cắt cụt rất nhỏ và không nghiêng về B: B 1 lượt, E2 3 lượt trên 110 câu [results/local_gpu/phan_tich_loi.md]. Câu q021 chạm trần 384 token ở cả tám phương pháp, tức là lỗi của câu hỏi chứ không của cách phân chia văn bản [results/local_gpu/phan_tich_loi.md].

**Hỏi:** Hai bộ số VPS và local_gpu khác nhau thì lấy bộ nào?

**Đáp:** Bộ chính của quyển là `results/local_gpu`, bộ VPS chỉ dùng kiểm chứng tái lập [results/bao_cao_so_sanh.md]. Ở tầng truy hồi, so từng dòng cho 925/952 dòng trùng tuyệt đối, 27 dòng lệch đều dính D, mọi lệch dưới 0,02 [results/local_gpu/buoc0.md]. Lượt cài sạch so với VPS cho 448/448 điểm chung và lệch 9 giá trị, cũng đều của D, ví dụ hạng nghịch đảo trung bình 0,5009 so với 0,4944 [results/local_gpu/kiem_cai_sach.md]. Nguyên nhân bảng VPS lệch ở các giá trị D này **chưa xác định** [results/local_gpu/kiem_cai_sach.md]. B không bị ảnh hưởng: R@5 0,791, R@1200 từ 0,782, hạng nghịch đảo trung bình 0,579 ở cả ba bộ [results/local_gpu/kiem_cai_sach.md]. Tầng trích dẫn thì không so từng câu được giữa hai máy, chỉ so được theo phân phối [results/local_gpu/buoc0.md].

---

### 8.3 Về đóng góp và tính mới

**Hỏi:** E là đề xuất của đồ án mà không hơn B, vậy đóng góp là gì?

**Đáp:** Đây là một kết quả âm, và đồ án ghi nhận đúng như vậy. Trên 110 câu, E đạt 0,564 trích dẫn khớp hoàn toàn, B đạt 0,536, hiệu số +0,027 [−0,009; +0,073] [results/bao_cao_so_sanh.md]. Khoảng tin cậy chứa 0 nên chưa có ý nghĩa thống kê; đồ án không tuyên bố E thay được B. Chỗ ghi nhận: mục 4 ý 5, bảng 110 câu ở mục 5, và câu chốt ở mục 6 của báo cáo so sánh [results/bao_cao_so_sanh.md]. Đóng góp nằm ở chỗ khác: phép tháo rời ba thành phần của E chỉ ra tầng cuối cắt ngữ nghĩa là thành phần duy nhất mà tắt đi làm E xấu đi có ý nghĩa, 0,171 so với E đầy đủ là −0,114 [−0,229; −0,029] [results/bao_cao_so_sanh.md].

**Hỏi:** Khác gì mã nguồn DSC 2026?

**Đáp:** Số đo chạy lại mã nguồn DSC 2026 trên dữ liệu của đồ án: chưa đo. Các tệp kết quả được phép dùng không chứa phép so sánh trực tiếp nào với mã nguồn đó. Phần nói được bằng số là thiết kế thực nghiệm: biến duy nhất thay đổi giữa các nhánh là cách phân chia văn bản, còn mô hình nhúng, cách truy hồi, k, mô hình sinh và prompt giữ nguyên [docs/do-an.md]. Trên khung đó, đồ án chạy tám phương pháp sinh trên sáu bộ chunk, 80 văn bản [results/local_gpu/khoi_so.md], kèm hai đối chứng chỉ đo truy hồi là A_H và B− và đối chứng A+ tách phần lợi do tiêu đề văn bản [docs/do-an.md]. Hội đồng hỏi sâu hơn thì phải đối chiếu mã nguồn DSC 2026 trực tiếp, việc này chưa làm.

**Hỏi:** So với các công trình đã có, đồ án thêm được gì?

**Đáp:** Bảng đối chiếu số với từng công trình đã công bố: chưa đo. Phần đồ án tự đo được là lượng hoá khoảng cách giữa hai lối cắt trên văn bản quy phạm pháp luật tiếng Việt. Phân chia theo cấu trúc hơn cửa sổ cố định +0,327 [+0,236; +0,409] về trích dẫn khớp hoàn toàn, nhưng chỉ +0,100 [+0,027; +0,164] về Recall@5 [results/bao_cao_so_sanh.md]. Chênh lệch này là bằng chứng cho cơ chế: nút thắt nằm ở khâu sinh trích dẫn, không nằm ở truy hồi. Số Điều mô hình tự đoán vì không có trong ngữ cảnh là 47/115 ở A và 17/126 ở B [results/bao_cao_so_sanh.md].

**Hỏi:** Cái gì là mới về mặt phương pháp luận?

**Đáp:** Thứ nhất, mọi hiệu số đều có khoảng tin cậy bootstrap ghép cặp 95%, 1.000 lần, phân tầng theo nhóm câu hỏi [results/bao_cao_so_sanh.md]. Thứ hai, mỗi thử nghiệm thêm đều có một cấu hình kiểm soát chạy lại cùng lượt; 14 biến kiểm soát × 110 câu trùng từng ký tự với bước 1 [results/bao_cao_so_sanh.md]. Thứ ba, sai số của chính bộ chấm được đo chứ không giả định: bộ bóc trích dẫn bằng regex khớp 0,825 [0,747; 0,883] với 120 nhãn tay [results/kiem_regex_trich_dan.md]. Thứ tư, kết luận được kiểm trên tập gold trung lập 34 câu, nơi khoảng gold không trùng ranh giới chunk nào của B, và vẫn giữ +0,441 [+0,324; +0,559] [results/bao_cao_so_sanh.md]. Thứ năm, toàn bộ đường cài được chạy lại trong thư mục trống và cho đúng ba số truy hồi của B: 0,791 Recall@5, 0,782 Recall@1200 từ, 0,579 hạng nghịch đảo trung bình [results/local_gpu/kiem_cai_sach.md].

**Hỏi:** Bộ câu hỏi có được tính là đóng góp không?

**Đáp:** Có phần, và phần đó đo được. Bộ chính gồm 110 câu trên 80 văn bản, chia năm nhóm, trong đó 34 câu gold trung lập và 76 câu gold trùng ranh giới [results/local_gpu/khoi_so.md]. Thêm bộ manh_con 35 câu nhắm vào chỗ B cắt mất ngữ cảnh, gồm tập mất câu dẫn 15 câu và tập tầng cuối 21 câu [results/local_gpu/khoi_so.md]. Việc dựng gold trung lập cho nhóm xuyên khoản được ghi lại đầy đủ: từ 100 cặp khoản có dẫn chiếu tường minh, qua bốn vòng lọc còn 4 ứng viên, cuối cùng chỉ dựng được 2 trên 3 câu bù [results/loi_phan_doan.md]. Hạn chế phải nói trước hội đồng: nhiều nhóm chỉ có 9–19 câu nên khoảng tin cậy rộng [results/bao_cao_so_sanh.md]. Bộ này chưa chạy trên kho mở rộng 212 văn bản: chưa đo.

**Hỏi:** Kết quả âm có được tính là kết quả không?

**Đáp:** Đồ án coi là có, vì chúng loại trừ được những hướng nghe hợp lý mà thực ra có hại. Mở rộng khối truy hồi lên cả Điều cha làm giảm trích dẫn: B+ và E2 đều −0,100 [−0,173; −0,018] so với B [results/bao_cao_so_sanh.md]. Cơ chế được xác nhận chứ không suy đoán: gắn lại nhãn khoản trong khối mở rộng cho E2n − E2 = +0,073 [+0,009; +0,136] và cứu 8 trên 10 câu B đúng mà E2 dẫn sai [results/bao_cao_so_sanh.md]. Mô hình sinh lớn hơn cũng không giúp: B·8b − B·4b = −0,055 [−0,136; +0,027], chưa có ý nghĩa thống kê, còn E3·8b − E3·4b = −0,118 [−0,191; −0,045] [results/bao_cao_so_sanh.md]. Lọc cụm sáo khỏi chuỗi nhúng không có tác dụng: Recall@5 +0,000, hạng nghịch đảo trung bình −0,001 [−0,005; +0,002], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Hai cải tiến dương duy nhất, prompt P1 cho B +0,064 [+0,018; +0,118] và E2n, đều sửa ở cách trình bày nhãn cho mô hình sinh [results/bao_cao_so_sanh.md].

---

### 8.4 Về ứng dụng

**Hỏi:** Có áp dụng thực tế được không, chi phí ra sao?

**Đáp:** Dùng được ở mức trợ lý tra cứu có người kiểm lại, chưa dùng được ở mức tự động. Trên 110 câu, phương pháp B đạt trích dẫn khớp hoàn toàn 0,536 và đủ gold 0,645 [results/bao_cao_so_sanh.md], tức gần một nửa số câu còn sai hoặc thừa Điều. Trong 110 lượt của B có 103 lượt đạt, 6 lượt từ chối và 1 lượt bị cắt cụt; từ chối và cắt cụt đều là câu trả lời không hợp lệ và vẫn nằm trong mẫu số [results/bao_cao_so_sanh.md]. Chi phí bằng tiền: chưa đo. Chi phí hiện vật đã đo: máy Intel Core i5-11400H, RTX 2050 4 GB VRAM, RAM 15,7 GB, mô hình sinh chiếm 3,0 GB VRAM [results/local_gpu/buoc0.md]; khoảng 8 GB đĩa trống, mô hình tải về 3,3 GB [README.md]. Mô hình sinh chạy tại chỗ qua endpoint tương thích OpenAI, không cần API key [docs/do-an.md].

**Hỏi:** Triển khai cần những gì, dựng lại từ máy trắng mất bao lâu?

**Đáp:** README ước tính 30–40 phút cho toàn bộ khâu cài, phần lớn là chờ tải [README.md]. Lần kiểm cài sạch đo thật từng bước: cài thư viện 381 s, tải mô hình 357 s, tải `docs.zip` 63 s, giải nén 9 s [results/local_gpu/kiem_cai_sach.md]. Ba chốt chặn sau cài: 140 test trong 8 s, chỉ mục khớp 17/17 trong 7 s, chạy truy hồi 47 s [results/local_gpu/kiem_cai_sach.md]. Khi chạy cần hai tiến trình song song: `llama-server` cho mô hình sinh và `uvicorn` cho trang web [README.md]. Lần cài sạch có một chỗ lệch README: lệnh `python` trên PATH là bí danh Microsoft Store nên phải dùng CPython 3.12.13 sẵn có [results/local_gpu/kiem_cai_sach.md].

**Hỏi:** Tốc độ sinh bao nhiêu, chạy được trên máy thường không?

**Đáp:** Trên RTX 2050, nhịp sinh đo trên 10 câu thật của B là 3,8 s/câu trung bình, trung vị 3,0 s, khoảng 22 token/s, prompt trung vị 2.034 token, trả lời 64 token, 0 lượt cắt cụt [results/local_gpu/buoc0.md]. Cùng cấu hình trên VPS, trung vị là 102 s/câu, tức GPU nhanh hơn khoảng 27 lần [results/local_gpu/buoc0.md]. Máy không có GPU vẫn chạy được: README ghi khoảng 70 giây một câu trên CPU [README.md]. Dùng mô hình lớn hơn không bù lại được tốc độ: Qwen3-8B chỉ nạp được 12/37 lớp lên GPU và mất 17,5 s/câu [results/local_gpu/thu_them.md], trong khi B·8b − B·4b = −0,055 [−0,136; +0,027], chưa có ý nghĩa thống kê [results/bao_cao_so_sanh.md]. Khâu dựng lại toàn bộ chỉ mục nặng hơn khâu hỏi đáp: dựng chunk 718 s, nhúng 17 chỉ mục 3.541 s, truy hồi 110 câu 28 s [results/local_gpu/buoc0.md].

**Hỏi:** Mở rộng sang loại văn bản khác thì làm thế nào?

**Đáp:** Phương pháp B gắn với cấu trúc Điều → khoản → điểm, nên lợi thế mất đi khi văn bản không có cấu trúc đó [results/bao_cao_so_sanh.md]. Trên 15 câu thuộc nhóm văn bản không chia Điều, cả tám phương pháp đều đạt 0,000 [results/bao_cao_so_sanh.md]. Sửa ở tầng prompt giúp được một phần: quy tắc P1 nâng nhóm này từ 0,000 lên 0,133 với C, B, B+, E, E2, và từ 0,067 lên 0,200 với E3 [results/bao_cao_so_sanh.md]. Khâu chuẩn hoá đầu vào đã thử ở quy mô lớn hơn: trên 212 văn bản ứng viên, số tiêu đề Điều vỡ khi crawl thô giảm từ 30/10.892 (0,28%) xuống 0 [results/local_gpu/khoi_so.md]. Truy hồi và trích xuất trích dẫn trên kho 212 văn bản: chưa đo.

**Hỏi:** Bảo trì ra sao khi luật thay đổi?

**Đáp:** Hai dạng văn bản khó nhất khi luật đổi đã được đo riêng. Với văn bản sửa đổi, tỷ lệ nhãn Điều sai của B là 35,7% trước và 1,5% (4/272) sau khi xử lý khối trích dẫn; với văn bản hợp nhất là 11,7% (43/368) trước và 3,2% (11/343) sau khi xử lý phần kèm theo [results/local_gpu/khoi_so.md]. Cập nhật đòi hỏi phân chia văn bản lại rồi nhúng lại; ở quy mô 80 văn bản, B cho 12.718 chunk [results/local_gpu/khoi_so.md] và toàn kho mất 718 s dựng chunk cùng 3.541 s nhúng [results/local_gpu/buoc0.md]. Chi phí cập nhật cho riêng một văn bản mới: chưa đo. Khâu giám sát chất lượng sau mỗi lần cập nhật còn sai số của chính nó: bộ trích xuất trích dẫn bằng regex khớp 0,825 [0,747; 0,883] với 120 nhãn tay [results/kiem_regex_trich_dan.md].

---

## 9. Ba câu chốt

1. Phân chia văn bản theo cấu trúc (B) đạt 0,536 trích dẫn khớp hoàn toàn, so với 0,209 của cửa sổ cố định (A): hiệu +0,327 [+0,236; +0,409] [results/bao_cao_so_sanh.md].
2. Cơ chế là nhãn Điều đi theo chunk: số Điều mô hình tự đoán giảm từ 47/115 ở A xuống 17/126 ở B [results/bao_cao_so_sanh.md].
3. E chỉ đạt 0,564 so với 0,536 của B, hiệu +0,027 [−0,009; +0,073], chưa có ý nghĩa thống kê; nhóm dẫn chiếu vẫn 0,111 [results/bao_cao_so_sanh.md].
---

## 10. MÂU THUẪN, cần kiểm

Mười một chỗ dưới đây hai tệp nguồn cho số khác nhau cho cùng một chỉ số, hoặc một tệp tự lệch với
chính nó. Báo cáo ghi cả hai giá trị, không tự chọn bên nào. Cần chốt trước khi đưa vào quyển.

**M1 — E3 ở nhóm `khong_co_dieu`, nghiêm trọng nhất.** [results/bao_cao_so_sanh.md] mục 4 viết "cả tám
phương pháp đều 0,000", nhưng [results/local_gpu/metrics_trich_dan.md] và [results/local_gpu/khoi_so.md] đều cho E3
= 0,067. Chính [results/bao_cao_so_sanh.md] cũng tự lệch: bảng thử thêm dòng P1 ghi "E3 từ 0,067 lên 0,200".
Câu "cả tám phương pháp đều 0,000" sai với E3.

**M2 — Số dòng lỗi của bộ trích xuất, lệch ngay trong một tệp.** [results/kiem_regex_trich_dan.md] phần tổng
kết mục 1c ghi A 8 · B 6 · B+ 7, nhưng bảng ở mục 1 của chính tệp đó cho A 7 / B 6 / B+ 5, còn tiêu
đề ở mục 2 ghi "B+ — 6 dòng" và liệt kê 6 dòng.

**M3 — Cận dưới khoảng tin cậy Wilson 95% của biến thể B+ sau khi sửa bộ trích xuất.**
[results/kiem_regex_trich_dan.md] ghi [0,681; 0,913]; [results/local_gpu/khoi_so.md] khối 3 ghi [0,680; 0,913]. Giá
trị điểm 0,825 thì hai tệp giống nhau. Lệch 0,001, nhiều khả năng do làm tròn.

**M4 — Hiệu 8B so với 4B Q4_K_M ở trích dẫn khớp hoàn toàn, ba giá trị khác nhau.**
[results/local_gpu/thu_them.md] mục B ghi −0,064 [−0,145; +0,018] và mục E3 ghi −0,055 [−0,136; +0,027];
[results/bao_cao_so_sanh.md] lại ghi B·8b − B·4b = −0,055 [−0,136; +0,027] và E3·8b − E3·4b = −0,118
[−0,191; −0,045]. Có dấu hiệu hai mục trong thu_them.md bị đảo giá trị cho nhau.

**M5 — Số dòng khớp khi tái lập bảng truy hồi.** [results/local_gpu/buoc0.md] ghi 925/952 dòng (lượt
`tai_lap_gpu`); [docs/do-an.md] ghi 926/953 dòng (lượt `tai_lap`). Hai tệp mô tả hai lượt tái lập khác
nhau nhưng cùng một phép so.

**M6 — Số dòng lệch khi so với bộ VPS.** [results/local_gpu/buoc0.md] ghi 27 dòng lệch trên 952 dòng;
[results/local_gpu/kiem_cai_sach.md] ghi lệch 9 giá trị trên 448 điểm chung. Hai phép so dùng script và phạm
vi khác nhau, nên hai con số không so trực tiếp được với nhau.

**M7 — Recall@5 của phương pháp C trên 110 câu.** [results/local_gpu/buoc0.md] ghi bộ VPS 0,754 và bộ local
0,755; [results/local_gpu/metrics_truy_hoi.md] và [results/local_gpu/khoi_so.md] ghi 0,755. Chính buoc0.md giải
thích cả hai cùng là 83/110, chỉ khác cách làm tròn.

**M8 — Dung lượng gói `pdf.zip`.** [docs/do-an.md] ghi 343 MB cho PDF của 60/80 văn bản; [README.md] ghi
785 MB ở cả bảng gói dữ liệu lẫn phần OCR.

**M9 — Nhịp sinh trên GPU.** [results/local_gpu/buoc0.md] ghi khoảng 22 token/s (10 câu thật, phương pháp B);
[docs/do-an.md] ghi `tools/chay-llm-gpu.sh` sinh khoảng 40 token/s.

**M10 — Phân loại thùng lỗi của câu q090.** [results/local_gpu/phan_tich_loi.md] mục 2 xếp q090 (B,
`dan_chieu`) vào thùng "truy hồi hụt", ghi chunk gold đầu tiên ở hạng 3 và độ phủ gold trong 50 ứng
viên bằng 0,00; [results/bao_cao_so_sanh.md] mục 4 lại mô tả Điều 248 có trong ngữ cảnh của B và lỗi nằm ở
khâu sinh trích dẫn.

**M11 — Môi trường chạy mô hình sinh.** [docs/do-an.md] mô tả llama-server chạy trên VPS Linux aarch64
không GPU; bộ số chính của quyển chạy trên RTX 2050 với bản CUDA và `-ngl 99`
[results/local_gpu/buoc0.md], [results/bao_cao_so_sanh.md]. Đây là hai lượt chạy khác nhau, nhưng do-an.md chưa ghi
rõ bộ nào là bộ chính.

Ngoài mười một chỗ trên, lượt kiểm số đã sửa 7 con số sai trong bản thảo so với tệp nguồn và thay
bằng giá trị đúng; những chỗ đó không còn là mâu thuẫn nên không liệt kê ở đây.

## 11. Các chỗ ghi "chưa đo"

Những nhóm dưới đây không có số trong các tệp nguồn được phép dùng. Báo cáo ghi "chưa đo" thay vì
ước lượng.

| # | Nhóm | Lý do |
|---|---|---|
| C1 | Toàn bộ kho mở rộng 212 văn bản và mọi lượt Kaggle: truy hồi, trích xuất, số chunk, kích thước chỉ mục, thời gian dựng, so sánh các phương pháp khi mở rộng kho | Thư mục `results/kaggle/` không tồn tại trên đĩa. Con số 212 chỉ xuất hiện như một tính năng tìm kiếm trong [README.md] |
| C2 | Cơ cấu kho 80 văn bản theo loại văn bản, năm ban hành, cơ quan ban hành, độ dài | Không tệp nguồn được phép nào có bảng đếm theo loại |
| C3 | Định nghĩa và cơ chế của các cấu hình Etat_d, Etat_k, Etat_n, Etren | Các tệp nguồn chỉ có tên và số đo, không nêu thành phần nào bị tắt. Riêng Etat_s có mô tả |
| C4 | Số chunk và trung vị từ của E2n và E3b | Khối 1 của [results/local_gpu/khoi_so.md] chỉ thống kê sáu bộ chunk: A, C, D, B, Eduoi, Echi_s |
| C5 | E3b trên toàn bộ 110 câu (khớp hoàn toàn, đủ gold, R@5, cắt cụt) | E3b chỉ xuất hiện ở các tập 26 câu, 9 câu và 35 câu manh_con |
| C6 | Xuất xứ "B là bản tham chiếu dùng lại từ mã nguồn DSC 2026" | Không tệp nguồn được phép nào ghi nhận điều này. Cần bổ sung dẫn nguồn trước khi khẳng định trong quyển |
| C7 | Khoảng tin cậy cho từng giá trị lẻ, và hiệu số giữa các biến thể E với nhau (ví dụ Echi_s − Eduoi) | Các tệp nguồn chỉ cho hiệu so với A và so với B |
| C8 | Hiệu B − A ở mức khoản tách theo loại gold; hiệu hạng nghịch đảo trung bình tách theo 5 nhóm kèm khoảng tin cậy | Nguồn chỉ cho hiệu ở mức Điều cho hai tập gold, và hai giá trị rời cho nhóm `xuyen_khoan` |
| C9 | Mức lợi của một tầng xếp hạng lại (rerank) và của việc tinh chỉnh mô hình nhúng | Chưa có lượt chạy nào. Đề xuất E3 kèm rerank bị bỏ khi duyệt ngày 30/10 [results/local_gpu/phan_tich_loi.md] |
| C10 | Thời gian và chi phí chạy cho prompt P1 và cho E2n; thời gian dựng chỉ mục | Không ghi trong các tệp nguồn. [results/local_gpu/thu_them.md] chỉ có nhịp 17,5 s/câu cho 8B |
| C11 | Phép so vân chunk ở bản cài sạch, và kết quả lệnh `rag.nhung --kiem` ở bước 0 local | [results/local_gpu/kiem_cai_sach.md] và [results/local_gpu/buoc0.md] không ghi hai phép này |
| C12 | Lý do riêng bảng VPS lệch 9 giá trị ở phương pháp D | [results/local_gpu/kiem_cai_sach.md] ghi là chưa xác định |

Hai nhóm đáng chú ý nhất là **C6** và **C9**. C6 vì bản tổng hợp được yêu cầu nêu B là bản tham chiếu
từ DSC 2026, mà không tệp nguồn nào chứng minh được; cần dẫn nguồn riêng. C9 vì "vì sao không dùng
rerank" là một câu hội đồng nhiều khả năng hỏi, và câu trả lời hiện chỉ dựa trên thiết kế, không dựa
trên số đo.

## 12. Ghi chú về thuật ngữ

Ngày 27/11 thuật ngữ đã được chốt là **"phân chia văn bản"**, theo tên đề tài đã đăng ký, và toàn repo
đã đổi theo: 79 chỗ trong 33 tệp gồm `docs/*.md`, `results/**/*.md`, `README.md` và các docstring, chuỗi
hiển thị trong mã. Tên tệp, tên hàm và tên biến giữ nguyên.

Một dòng được cố ý chừa lại: `results/bao_cao_tien_do_2026-10-23.md` ghi lại việc hồi 23/10 đã đổi
"phân chia" thành "phân đoạn" theo góp ý của thầy. Dòng đó là bản ghi lịch sử, đổi đi sẽ thành vô
nghĩa; ngay dưới nó có thêm dòng ghi chú ngày 27/11.
