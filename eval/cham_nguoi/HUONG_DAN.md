# Chấm câu trả lời (50 dòng trong mau.csv)

Mỗi dòng có câu hỏi, đáp án gốc (nguyên văn điều luật) và câu trả lời của hệ thống. Tên phương pháp đã ẩn, đừng mở `khoa.json`.

`dung_0_2`: nội dung có đúng quy định không
- 2: đúng hết, không có ý sai
- 1: có ý đúng nhưng kèm ít nhất một ý sai hoặc diễn giải lệch
- 0: sai, hoặc trả lời "không đủ căn cứ" dù đáp án có trong đoạn gốc

`du_0_2`: có đủ điều kiện, ngoại lệ, các trường hợp trong đáp án gốc không
- 2: đủ những ý cần để trả lời câu hỏi
- 1: thiếu một phần (ví dụ bỏ ngoại lệ, thiếu một trường hợp)
- 0: thiếu phần chính, hoặc từ chối trả lời

Chỉ chấm nội dung, không chấm số Điều được trích dẫn (đã có độ đo riêng).
