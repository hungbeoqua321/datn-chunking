# Hệ thống hỏi đáp VBQPPL: đầu vào, đầu ra, pipeline, mô hình

## 1. Đầu vào và đầu ra

| | Nội dung | Ví dụ |
|---|---|---|
| **Đầu vào** | Một câu hỏi tiếng Việt về pháp luật | "Ai quy định điều kiện cấp Giấy chứng nhận đủ điều kiện hoạt động dịch vụ tồn trữ hóa chất?" |
| **Đầu ra** | Câu trả lời ngắn, mỗi ý kèm căn cứ dạng "Điều X khoản Y của <số hiệu>". Nếu ngữ cảnh không đủ: "Không đủ căn cứ trong ngữ cảnh được cung cấp." | "Chính phủ quy định … Điều 14 khoản 7 của 69/2025/QH15." |
| Đầu ra phụ (web) | Danh sách đoạn đã truy hồi, kèm số hiệu, Điều, khoản và điểm số | |

## 2. Pipeline

```
 NGOẠI TUYẾN (chạy một lần)                                        TRỰC TUYẾN (mỗi câu hỏi)
 ┌───────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐     ┌────────────┐
 │1 Thu thập     │→ │2 Chuẩn hoá   │→ │3 Phân đoạn   │→ │4 Nhúng   │     │ Câu hỏi    │
 │ vbpl.vn, HTML │  │ HTML → text  │  │ (chunking)   │  │ halong   │     └─────┬──────┘
 │ 80 văn bản    │  │ bỏ Căn cứ,   │  │ A/C/D/B/…    │  │ 768 chiều│           │ 5 nhúng câu hỏi
 └───────────────┘  │ Nơi nhận     │  └──────────────┘  └────┬─────┘           ▼
                    └──────────────┘                         │  chỉ mục   ┌────────────┐
                                                             └──────────→ │6 Truy hồi  │ cosine, top-50
                                                                          └─────┬──────┘
                                                                                ▼
                                                                          ┌────────────┐
                                                                          │7 Dựng ngữ  │ lấp 1.200 từ
                                                                          │  cảnh      │
                                                                          └─────┬──────┘
                                                                                ▼
                                                                          ┌────────────┐
                                                                          │8 Sinh (LLM)│ Qwen3-4B
                                                                          └─────┬──────┘
                                                                                ▼
                                                                    Câu trả lời + trích dẫn
                                                                                ▼
                                                                  (đánh giá) 9 Bóc và chấm trích dẫn
```

| Bước | Làm gì | Mã nguồn |
|---|---|---|
| 1 Thu thập | Tải HTML và metadata (số hiệu, trích yếu, cây cấu trúc) của 80 văn bản từ vbpl.vn (trong đó 10 văn bản hành chính), khoảng 1,54 triệu từ | `crawl/vbpl.py`, `crawl/thu_thap.py` |
| 2 Chuẩn hoá | Chỉ xuống dòng ở thẻ khối; gộp tiêu đề Điều bị ngắt dòng; Unicode NFC, sửa "Ð"→"Đ"; bỏ "Căn cứ…" ở đầu, "Nơi nhận" và chữ ký ở cuối | `crawl/chuan_hoa.py` |
| 3 Phân đoạn | Biến số duy nhất của thực nghiệm (mục 3) | `chunking/*.py` |
| 4 Nhúng | Mỗi chunk thành một vector 768 chiều, chuẩn hoá L2, lưu memmap | `rag/nhung.py`, `rag/chi_muc.py` |
| 5–6 Truy hồi | Nhúng câu hỏi (không thêm tiền tố), tích vô hướng với ma trận chunk, lấy 50 ứng viên | `rag/truy_hoi.py: tim` |
| 7 Dựng ngữ cảnh | Lấy **chunk nguyên** theo thứ hạng cho tới khi chunk kế tiếp không còn vừa 1.200 từ. Không cắt dở chunk nào. Mọi phương pháp có cùng giới hạn số từ | `rag/truy_hoi.py: ngu_canh` |
| 8 Sinh | Gọi LLM qua API tương thích OpenAI (mục 4) | `rag/sinh.py` |
| 9 Chấm | Bóc "Điều X khoản Y của <số hiệu>" bằng regex (khớp nhãn tay 0,825), so với gold | `eval/trich_dan.py`, `eval/cham_trich_dan.py` |

## 3. Phân đoạn: các phương pháp

| Ký hiệu | Cách cắt | Ghi chú |
|---|---|---|
| A | Cửa sổ cố định 300 từ | Đường cơ sở |
| C | Gom câu nguyên tới 300 từ | Đường cơ sở |
| D | Ngữ nghĩa: cắt ở chỗ khoảng cách cosine giữa hai cụm 3 câu vượt phân vị 95 [32] | Đường cơ sở |
| B+ | Điều → khoản → điểm; lúc sinh mở rộng lên cả Điều cha | Bản tham chiếu [23] |
| **B** | Điều → khoản → điểm, ngưỡng 350 từ; đơn vị còn dài thì cửa sổ 300 từ; tiền tố "[Số hiệu] [Trích yếu] > Chương > Điều N. Tên > Khoản k > Điểm a" | Phương pháp của đồ án |
| B + P10 | Như B, nhưng đơn vị còn dài thì chia ngữ nghĩa trong phạm vi đơn vị, phân vị 10 | Mục 4.5 của đồ án |
| **KS·P1N** | B + P10; văn bản không chia Điều thì gom câu ≤ 100 từ; lời nhắc P1; nhãn nguồn N | **Cao nhất trên bộ dùng để chọn** (mục 4.6 của đồ án), mới ở mức dấu hiệu, chưa phải khuyến nghị: trích dẫn 0,536 → 0,600 (110 câu), 0,238 → 0,524 (21 câu đơn vị dài). Trên 170 câu giữ lại (cùng mục 4.6) chỉ còn +0,024, chưa kết luận; nhóm không chia Điều 0 → 0,190 nhưng chỉ dựa trên 4 câu |

## 4. Mô hình dùng ở từng bước

| Bước | Mô hình | Thông số |
|---|---|---|
| Nhúng (chunk, câu hỏi, cụm câu của D/P) | **halong_embedding** [33]: tinh chỉnh từ multilingual-e5-base (XLM-RoBERTa), cho tiếng Việt | 768 chiều, mean pooling, chuẩn hoá L2, **tối đa 512 token**; không tiền tố "query:/passage:" |
| Sinh câu trả lời | **Qwen3-4B-Instruct-2507**, lượng tử Q4_0 (GGUF) | Chạy bằng llama.cpp `llama-server` [35]; n_ctx 4.096; nhiệt độ 0; seed 42; tối đa 384 token trả lời; không cache prompt |
| (Thử thêm) | Qwen3-8B Q4_K_M; 4B Q4_K_M | Không tốt hơn 4B Q4_0 (Bảng 4.15 của quyển) |

Phần cứng thực nghiệm: RTX 2050 4 GB (toàn bộ 37 lớp của 4B lên GPU), khoảng 4,2 giây một câu.
Hệ thống thử nghiệm (FastAPI, `web/app.py`) chạy tại chỗ trên máy cá nhân, theo README; `deploy/` là cấu hình dịch vụ nếu muốn chạy trên VPS.

## 5. LLM xử lý thế nào

1. **Lời nhắc hệ thống** (giống hệt cho mọi phương pháp, `rag/sinh.py: HE_THONG`):
   - chỉ trả lời dựa trên NGỮ CẢNH;
   - mỗi ý ghi căn cứ "Điều X khoản Y của <số hiệu>", số hiệu chép nguyên văn từ dòng `[Nguồn: …]`;
   - không đủ căn cứ thì trả lời đúng một câu từ chối.
   - (P1, chỉ dùng khi thử nghiệm, không giữ vì không lặp lại trên bộ 170 câu) chỉ ghi số Điều khi chính đoạn đó có chữ "Điều X"; đoạn không có
     Điều thì chỉ ghi số hiệu (`eval/thu_them.py: HE_THONG_P1`).
   - (N) chunk của văn bản không chia Điều được thêm dòng "(Văn bản này không chia Điều; căn cứ chỉ ghi số
     hiệu.)" ngay trên thân. Dòng này chỉ thêm khi sinh, chuỗi nhúng không đổi.
2. **Tin nhắn người dùng**:
   ```
   NGỮ CẢNH:
   [Đoạn 1] [Nguồn: 69/2025/QH15]
   [69/2025/QH15] [Luật Hóa chất] > Chương II > Điều 14. … > Khoản 7
   <thân chunk>

   [Đoạn 2] [Nguồn: …]
   …
   CÂU HỎI: <câu hỏi>
   ```
3. **Kiểm cắt cụt** trước và sau mỗi lần gọi (`rag/sinh.py: goi`): đếm token bằng tokenizer của chính mô hình
   (`/tokenize`). Nếu prompt cộng 384 token vượt n_ctx, server nhận thiếu token, chạm trần, hoặc
   `finish_reason = length` thì đánh dấu "cắt trần" (tính là sai) hoặc dừng cả job. Không có số liệu nào đến từ
   lần gọi bị cắt ngầm.
4. **Nhật ký**: mỗi lần gọi ghi một dòng vào `results/gen/nhat_ky_goi.jsonl` (token, thời gian, lý do dừng).
5. **Chấm**: bóc trích dẫn khỏi câu trả lời. "Trích dẫn đúng" = đúng số hiệu và đúng Điều, đủ mọi gold,
   không trích thừa. Văn bản không chia Điều thì trích dẫn đúng là chỉ số hiệu.
