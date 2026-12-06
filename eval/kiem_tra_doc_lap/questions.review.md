# Duyệt bộ câu hỏi đánh giá (nháp)

> **Người duyệt: AI (Claude), không phải người.** Bốn tác tử duyệt song song theo tiêu chí của bộ chính (đáp án nằm trong gold, hỏi đúng gold, rõ lĩnh vực, không lộ số hiệu/Điều, đúng ý đồ nhóm); câu bị xoá và câu viết lại kèm lý do trong `duyet_ai.json`. Khác bộ chính 110 câu (người duyệt).

Mỗi câu: sửa `Trạng thái:` (GIỮ / XOÁ; câu dự phòng đổi DỰ PHÒNG → GIỮ nếu muốn dùng) và sửa thẳng dòng `Câu hỏi:`. Xong chạy `python -m eval.duyet --chot`.

Tổng 208 câu nháp; cần giữ: don_gian 50 (trung lập ≥ 0), xuyen_khoan 25 (trung lập ≥ 0), dan_chieu 20 (trung lập ≥ 0), dieu_dai 25 (trung lập ≥ 0), khong_co_dieu 25 (trung lập ≥ 0), don_vi_dai 30 (trung lập ≥ 0).

**TRUNG LẬP** = gold cố ý KHÔNG trùng ranh giới cấu trúc (1–3 câu bắt đầu giữa khoản/điểm/đoạn, có thể vắt sang khoản kế) — tập số chính của báo cáo. Câu không ghi TRUNG LẬP có gold trùng ranh giới khoản (B có lợi thế cấu trúc), báo riêng. Câu DỰ PHÒNG: đổi thành GIỮ nếu muốn thay câu bị XOÁ cùng nhóm, cùng loại gold.

## q501 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Viên chức có thời gian giữ chức danh tương đương thì phải giữ chức danh Tìm kiếm cứu nạn hàng hải hạng II ít nhất bao lâu mới được đăng ký dự thi hoặc xét thăng hạng?

*Đáp án nháp của mô hình:* Cần có ít nhất 01 năm giữ chức danh nghề nghiệp Tìm kiếm cứu nạn hàng hải hạng II tính đến ngày hết thời hạn nộp hồ sơ đăng ký dự thi hoặc xét thăng hạng.


**Gold: 38/2022/TT-BGTVT Điều 4 khoản 4 điểm a**

> Trường hợp có thời gian tương đương thì phải có ít nhất 01 năm (đủ 12 tháng) giữ chức danh nghề nghiệp Tìm kiếm cứu nạn hàng hải hạng II tính đến ngày hết thời hạn nộp hồ sơ đăng ký dự thi hoặc xét thăng hạng;

---
## q502 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Trong công ty cổ phần, khi cổ đông yêu cầu triệu tập họp Đại hội đồng cổ đông vì Hội đồng quản trị vi phạm thì phải kèm theo những tài liệu gì?

*Đáp án nháp của mô hình:* Cần có tài liệu, chứng cứ về các vi phạm của hội đồng quản trị, mức độ vi phạm hoặc về các quyết định vượt quá thẩm quyền.


**Gold: 59/2020/QH14 Điều 115 khoản 4**

> Kèm theo yêu cầu triệu tập họp phải có các tài liệu, chứng cứ về các vi phạm của Hội đồng quản trị, mức độ vi phạm hoặc về quyết định vượt quá thẩm quyền.

---
## q503 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo pháp luật dân sự, khi tính mạng bị xâm phạm mà các bên không thỏa thuận được mức bồi thường tổn thất về tinh thần thì mức tối đa là bao nhiêu?

*Đáp án nháp của mô hình:* Tối đa sáu mươi tháng lương tối thiểu do Nhà nước quy định


**Gold: 33/2005/QH11 Điều 610 khoản 2**

> Mức bồi thường bù đắp tổn thất về tinh thần do các bên thoả thuận; nếu không thoả thuận được thì mức tối đa không quá sáu mươi tháng lương tối thiểu do Nhà nước quy định.

---
## q504 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Trong lĩnh vực đào tạo, sát hạch lái xe quân sự, Hội đồng làm việc cần bao nhiêu thành viên tham dự và quyết định theo nguyên tắc nào?

*Đáp án nháp của mô hình:* Cần có ít nhất hai phần ba số thành viên tham dự và quyết định theo đa số, nếu ý kiến chia đôi thì thực hiện theo quyết định của Chủ tịch Hội đồng.


**Gold: 131/2026/TT-BQP Điều 25 khoản 2**

> Hội đồng làm việc phải có ít nhất hai phần ba số thành viên tham dự, quyết định theo đa số, trường hợp các thành viên trong Hội đồng có ý kiến ngang nhau thì thực hiện theo quyết định của Chủ tịch Hội đồng.

---
## q505 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo Bộ luật Lao động, nếu người sử dụng lao động và ban chấp hành công đoàn cơ sở không thỏa thuận được về vấn đề phải thỏa thuận thì hai bên phải làm gì?

*Đáp án nháp của mô hình:* Họ phải báo cáo lên cơ quan hoặc tổ chức có thẩm quyền.


**Gold: 10/2012/QH13 Điều 192 khoản 7**

> Trong trường hợp không thỏa thuận được, hai bên phải báo cáo với cơ quan, tổ chức có thẩm quyền.

---
## q506 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Khi yêu cầu tòa án quản lý tài sản của một người vắng mặt, cần cung cấp những tài liệu gì?

*Đáp án nháp của mô hình:* Cần cung cấp thông tin về tình hình tài sản của người đó, việc quản lý tài sản hiện có và danh sách những người thân thích của người đó.


**Gold: 24/2004/QH11 Điều 324 khoản 3**

> Trong trường hợp có yêu cầu Toà án áp dụng biện pháp quản lý tài sản của người vắng mặt thì phải cung cấp tài liệu về tình hình tài sản của người đó, việc quản lý tài sản hiện có và danh sách những người thân thích của người đó.

---
## q507 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi doanh nghiệp có vốn đầu tư nước ngoài muốn trả lại số tiền đã dùng để chuẩn bị đầu tư tại Việt Nam cho nhà đầu tư nước ngoài, thì cần làm gì?

*Đáp án nháp của mô hình:* Phải trừ đi các chi phí hợp pháp liên quan đến hoạt động chuẩn bị đầu tư tại Việt Nam trước khi trả lại số tiền cho nhà đầu tư nước ngoài.


**Gold: 38/2026/TT-NHNN Điều 5 khoản 2 điểm b**

> Trường hợp chuyển thành khoản vay nước ngoài, tổ chức kinh tế có vốn đầu tư nước ngoài tuân thủ quy định của pháp luật về vay, trả nợ nước ngoài;
> c) Chuyển trả cho nhà đầu tư nước ngoài, doanh nghiệp thành viên số tiền đã chuyển để thực hiện hoạt động chuẩn bị đầu tư sau khi đã trừ đi các chi phí hợp pháp liên quan đến hoạt động chuẩn bị đầu tư tại Việt Nam.

---
## q508 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Đối với thuyền viên làm việc trên tàu biển, ngày nghỉ lễ, tết, nghỉ việc riêng hay nghỉ không lương có được tính vào số ngày nghỉ hằng năm không?

*Đáp án nháp của mô hình:* Không, những ngày nghỉ lễ, tết hoặc nghỉ không hưởng lương theo quy định pháp luật không được tính vào số ngày nghỉ hằng năm.


**Gold: 95/2015/QH13 Điều 64 khoản 2**

> Ngày nghỉ lễ, tết, nghỉ việc riêng, nghỉ không hưởng lương theo quy định của pháp luật không tính vào số ngày nghỉ hằng năm.

---
## q509 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo tiêu chuẩn, định mức xe ô tô chuyên dùng trong lĩnh vực y tế, một xe ô tô thông thường cần điều kiện gì để được tính là xe chuyên dùng phục vụ khám chữa bệnh, phòng chống dịch, kiểm nghiệm?

*Đáp án nháp của mô hình:* Xe ô tô phải được trang bị thiết bị chuyên dùng dành riêng cho các hoạt động như khám bệnh, chữa bệnh, phòng chống dịch, kiểm nghiệm.


**Gold: 379/2026/NĐ-CP Điều 27 khoản 1 điểm c**

> Xe ô tô khác có gắn thiết bị chuyên dùng dành riêng cho các hoạt động khám bệnh, chữa bệnh, phòng, chống dịch, kiểm nghiệm.

---
## q510 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: XOÁ
Câu hỏi: Trong trường hợp nào thì hành vi bị coi là thực hiện tội phạm rất nghiêm trọng hoặc đặc biệt nghiêm trọng?

*Đáp án nháp của mô hình:* Khi hành vi đó được thực hiện nhằm gây ra hậu quả rất nghiêm trọng hoặc đặc biệt nghiêm trọng.


**Gold: 100/2015/QH13 Điều 359 khoản 4**

> b) Để thực hiện tội phạm rất nghiêm trọng hoặc tội phạm đặc biệt nghiêm trọng.

---
## q511 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu doanh nghiệp không thể gửi báo cáo qua Nền tảng quản lý thương mại và thị trường thì phải làm gì?

*Đáp án nháp của mô hình:* Phải thực hiện theo phương thức khác mà Bộ Công Thương đã thông báo.


**Gold: 47/2026/TT-BCT Điều 7 khoản 2**

> Trường hợp chưa thực hiện được việc gửi báo cáo qua Nền tảng quản lý thương mại và thị trường thì thực hiện theo phương thức khác do Bộ Công Thương thông báo.

---
## q512 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Trong lĩnh vực giáo dục, đào tạo, ngành, nghề đặc thù là những ngành, nghề thuộc lĩnh vực nào?

*Đáp án nháp của mô hình:* Các ngành, nghề thuộc lĩnh vực nghệ thuật, thể dục, thể thao được coi là đặc thù.


**Gold: 68/2026/TT-BGDĐT Điều 2 khoản 1**

> 1. Ngành, nghề đặc thù là các ngành, nghề thuộc lĩnh vực nghệ thuật, thể dục, thể thao trong danh mục ngành, nghề đặc thù do Bộ Giáo dục và Đào tạo ban hành theo quy định của pháp luật chuyên ngành.

---
## q513 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong tố tụng dân sự, một đương sự có thể được nhiều người cùng bảo vệ quyền và lợi ích hợp pháp trong vụ án không?

*Đáp án nháp của mô hình:* Có, nhiều người có thể cùng bảo vệ quyền và lợi ích hợp pháp của một đương sự trong vụ án.


**Gold: 24/2004/QH11 Điều 63 khoản 3**

> Nhiều người bảo vệ quyền và lợi ích hợp pháp của đương sự có thể cùng bảo vệ quyền và lợi ích hợp pháp của một đương sự trong vụ án.

---
## q514 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Khi phát hành trái phiếu có lãi suất thả nổi hoặc kết hợp cố định và thả nổi, doanh nghiệp cần làm gì để thông báo lãi suất cho nhà đầu tư?

*Đáp án nháp của mô hình:* Doanh nghiệp phải công bố thông tin cho nhà đầu tư về lãi suất thực tế áp dụng, với thời gian công bố chậm nhất là 01 ngày làm việc trước khi trả lãi cho nhà đầu tư.


**Gold: 200/2026/NĐ-CP Điều 31 khoản 4**

> Trường hợp trái phiếu có lãi suất thả nổi hoặc kết hợp giữa lãi suất cố định và thả nổi, doanh nghiệp phát hành công bố thông tin cho nhà đầu tư sở hữu trái phiếu và Sở giao dịch chứng khoán lãi suất thực tế áp dụng cho các kỳ tính lãi chậm nhất 01 ngày làm việc trước thời điểm thực hiện trả lãi cho nhà đầu tư sở hữu trái phiếu theo hướng dẫn của Bộ trưởng Bộ Tài chính.

---
## q515 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi tuyển dụng viên chức, thời gian thi thực hành và thời gian chuẩn bị được xác định như thế nào?

*Đáp án nháp của mô hình:* Thời gian thi thực hành và thời gian chuẩn bị được người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định, căn cứ vào tính chất và đặc điểm hoạt động nghề nghiệp của vị trí việc làm cần tuyển.


**Gold: 259/2026/NĐ-CP Điều 13 khoản 2 điểm c**

> Thời gian thực hành: Thời gian thi thực hành và thời gian chuẩn bị do người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định căn cứ vào tính chất, đặc điểm hoạt động nghề nghiệp của vị trí việc làm cần tuyển;

---
## q516 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Thông tư cũ năm 2020 hướng dẫn kế toán nghiệp vụ thi hành án dân sự hiện còn được áp dụng nữa không?

*Đáp án nháp của mô hình:* Thông tư hướng dẫn kế toán nghiệp vụ thi hành án dân sự của Bộ Tài chính thay thế Thông tư 78/2020/TT-BTC

**Cờ tự động:** trùng từ cao (86%)

**Gold: 107/2026/TT-BTC Điều 12 khoản 2**

> 2. Thông tư số 78/2020/TT-BTC ngày 14/8/2020 của Bộ Tài chính hướng dẫn kế toán nghiệp vụ thi hành án dân sự hết hiệu lực thi hành kể từ ngày Thông tư này có hiệu lực thi hành.

---
## q517 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Nếu trong quá trình thực hiện công tác kiểm định, hiệu chuẩn thiết bị, đơn vị Công an ở địa phương gặp khó khăn thì cần làm gì?

*Đáp án nháp của mô hình:* Cần báo cáo lên Bộ Công an qua Cục Pháp chế và cải cách hành chính, tư pháp để được hướng dẫn kịp thời.


**Gold: 150/2026/TT-BCA Điều 8 khoản 2**

> Trong quá trình thực hiện, nếu có khó khăn, vướng mắc, Công an đơn vị, địa phương báo cáo về Bộ Công an (qua Cục Pháp chế và cải cách hành chính, tư pháp) để được hướng dẫn kịp thời./.

---
## q518 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Việc kết nối, cung cấp và chia sẻ dữ liệu về hoạt động của Sở giao dịch hàng hóa với cơ quan quản lý được thực hiện qua kênh nào?

*Đáp án nháp của mô hình:* Doanh nghiệp cần kết nối dữ liệu thông qua Nền tảng quản lý thương mại và thị trường hoặc các phương thức khác do Bộ Công Thương thông báo.


**Gold: 47/2026/TT-BCT Điều 5 khoản 2**

> 2. Việc kết nối, cung cấp và chia sẻ dữ liệu được thực hiện thông qua Nền tảng quản lý thương mại và thị trường hoặc phương thức khác do Bộ Công Thương thông báo.

---
## q519 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi người nộp thuế thay đổi, bổ sung thông tin về nghĩa vụ khai thuế thì các thông tin thay đổi có hiệu lực từ thời điểm nào?

*Đáp án nháp của mô hình:* Nghĩa vụ khai thuế sẽ chấm dứt đối với một loại thuế hoặc một mẫu hồ sơ khai thuế cụ thể.


**Gold: 19/2021/TT-BTC Điều 15 khoản 2 điểm b**

> Các thông tin thay đổi, bổ sung có hiệu lực kể từ thời điểm nghĩa vụ khai thuế được cập nhật.
> 3. Chấm dứt nghĩa vụ khai thuế
> a) Người nộp thuế thay đổi thông tin nghĩa vụ khai thuế dẫn đến chấm dứt nghĩa vụ khai thuế đối với một loại thuế, một mẫu hồ sơ khai thuế thực hiện theo quy định tại khoản 2 Điều này.

---
## q520 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Quyết định đình công của tổ chức đại diện người lao động phải có những nội dung gì?

*Đáp án nháp của mô hình:* Phải có kết quả lấy ý kiến đình công, thời điểm và địa điểm đình công, phạm vi tiến hành, yêu cầu của người lao động, cũng như thông tin về người đại diện của tổ chức đại diện người lao động và lãnh đạo đình công.


**Gold: 45/2019/QH14 Điều 202 khoản 2**

> 2. Quyết định đình công phải có các nội dung sau đây:
> a) Kết quả lấy ý kiến đình công;
> b) Thời điểm bắt đầu đình công, địa điểm đình công;
> c) Phạm vi tiến hành đình công;
> d) Yêu cầu của người lao động;
> đ) Họ tên, địa chỉ liên hệ của người đại diện cho tổ chức đại diện người lao động tổ chức và lãnh đạo đình công.

---
## q521 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu các bên không đạt được thống nhất trong việc xử lý kỷ luật đối với một luật sư, thì ai sẽ xem xét và quyết định?

*Đáp án nháp của mô hình:* Liên đoàn Luật sư Việt Nam sẽ xem xét việc xử lý kỷ luật sau khi thống nhất ý kiến với Bộ Tư pháp.


**Gold: 364/2026/NĐ-CP Điều 28 khoản 2**

> Trường hợp không thống nhất được thì Liên đoàn Luật sư Việt Nam xem xét việc xử lý kỷ luật trên cơ sở thống nhất ý kiến với Bộ Tư pháp.
> 3. Việc xử lý kỷ luật theo quy định của pháp luật về cán bộ, công chức, viên chức, pháp luật có liên quan và việc xử lý kỷ luật theo quy định của Điều lệ Liên đoàn Luật sư Việt Nam được thực hiện độc lập.

---
## q522 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Kim cương có những đặc điểm gì nổi bật về mặt khoa học và vật lý?

*Đáp án nháp của mô hình:* Kim cương là loại khoáng sản tự nhiên, có độ cứng cao nhất (10 trên thang độ cứng Mohs), khối lượng riêng khoảng 3,52, và chỉ số khúc xạ bằng 2,42.


**Gold: 48/2026/TT-BCT Điều 3 khoản 1**

> 1. Kim cương là loại khoáng sản tự nhiên được cấu thành chủ yếu từ các-bon tinh thể nguyên chất sắp xếp đẳng thước, thang độ cứng Mohs (trầy xước) bằng 10, có khối lượng riêng xấp xỉ bằng 3,52 và có chỉ số khúc xạ bằng 2,42.

---
## q523 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi điều chỉnh bổ sung hợp đồng xây dựng đã ký trước khi quy định mới có hiệu lực, phần khối lượng điều chỉnh bổ sung phát sinh sau đó được áp dụng theo quy định nào?

*Đáp án nháp của mô hình:* Khối lượng điều chỉnh bổ sung phát sinh từ ngày Thông tư có hiệu lực sẽ được thực hiện theo quy định trong Thông tư này.


**Gold: 65/2026/TT-BXD Điều 4**

> Trường hợp điều chỉnh bổ sung hợp đồng thì khối lượng điều chỉnh bổ sung phát sinh kể từ ngày Thông tư này có hiệu lực thi hành thực hiện theo quy định tại Thông tư này./.

---
## q524 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Khi đánh giá, xếp loại chất lượng viên chức ở đơn vị sự nghiệp công lập, phải lấy ý kiến nhận xét của cấp ủy đảng nào?

*Đáp án nháp của mô hình:* Cần lấy ý kiến nhận xét, đánh giá của cấp ủy đảng đơn vị nơi viên chức công tác.


**Gold: 233/2026/NĐ-CP Điều 15 khoản 2**

> c) Lấy ý kiến nhận xét, đánh giá của cấp ủy đảng đơn vị nơi viên chức công tác.

---
## q525 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Quyết định cho phép của cơ quan có thẩm quyền đối với cơ sở giáo dục được gửi cho cơ sở giáo dục và công bố công khai bằng cách nào?

*Đáp án nháp của mô hình:* Cơ sở giáo dục có thể gửi mẫu đăng ký hoạt động trực tiếp hoặc qua dịch vụ bưu chính cho cơ sở giáo dục và công bố công khai trên các phương tiện thông tin đại chúng, trang thông tin điện tử của cơ quan có thẩm quyền.


**Gold: 360/2026/NĐ-CP Điều 38 khoản 3 điểm b**

> Quyết định cho phép theo Mẫu số 08 Phụ lục kèm theo Nghị định này, được gửi trực tiếp hoặc qua dịch vụ bưu chính cho cơ sở giáo dục và công bố công khai trên các phương tiện thông tin đại chúng, trang thông tin điện tử của cơ quan của cấp có thẩm quyền.

---
## q526 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Ở Việt Nam, quyền sở hữu của một chiếc máy bay dân dụng hoặc con tàu biển được xác định theo luật nào?

*Đáp án nháp của mô hình:* Quyền sở hữu của máy bay dân dụng hoặc tàu biển tại Việt Nam được xác định theo pháp luật về hàng không dân dụng và pháp luật về hàng hải của Việt Nam.


**Gold: 33/2005/QH11 Điều 766 khoản 4**

> Việc xác định quyền sở hữu đối với tàu bay dân dụng và tàu biển tại Việt Nam phải tuân theo pháp luật về hàng không dân dụng và pháp luật về hàng hải của Cộng hoà xã hội chủ nghĩa Việt Nam.

---
## q527 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu người hoặc pháp nhân thương mại bị kết án lại phạm tội mới trong thời hạn thời hiệu thi hành bản án thì thời hiệu được tính như thế nào?

*Đáp án nháp của mô hình:* Thời hiệu xử lý sẽ được tính lại kể từ ngày người đó hoặc doanh nghiệp thực hiện hành vi phạm tội mới.


**Gold: 100/2015/QH13 Điều 60 khoản 4**

> Nếu trong thời hạn quy định tại khoản 2 và khoản 3 Điều này, người bị kết án, pháp nhân thương mại bị kết án lại thực hiện hành vi phạm tội mới, thì thời hiệu tính lại kể từ ngày thực hiện hành vi phạm tội mới.

---
## q528 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Trong chương trình đào tạo lái xe quân sự, học viên phải thực hành lái xe kéo rơ moóc hoặc khí tài quân sự trên loại đường như thế nào?

*Đáp án nháp của mô hình:* Người điều khiển xe máy chuyên dụng trong quân sự cần thực hành lái xe kéo rơ moóc, sơ mi rơ moóc hoặc khí tài quân sự trên đường có mật độ giao thông trung bình.


**Gold: 131/2026/TT-BQP Điều 38 khoản 3**

> 3. Thực hành lái xe kéo rơ moóc, sơ mi rơ moóc hoặc khí tài quân sự trên đường có mật độ giao thông trung bình.

---
## q529 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Thu nhập của hộ, cá nhân kinh doanh có doanh thu thấp có bị tính là thu nhập từ kinh doanh chịu thuế thu nhập cá nhân không?

*Đáp án nháp của mô hình:* Hộ, cá nhân kinh doanh có doanh thu dưới mức quy định tại khoản 25 Điều 5 của Luật Thuế giá trị gia tăng thì không phải chịu thuế giá trị gia tăng.


**Gold: 48/2024/QH15 Điều 17**

> Thu nhập từ kinh doanh quy định tại khoản này không bao gồm thu nhập của hộ, cá nhân sản xuất, kinh doanh có doanh thu dưới mức quy định tại khoản 25 Điều 5 của Luật Thuế giá trị gia tăng."

---
## q530 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Cổ phiếu do công ty cổ phần phát hành bị ghi sai nội dung hoặc hình thức thì cổ đông có bị thiệt quyền lợi không và ai chịu trách nhiệm về thiệt hại?

*Đáp án nháp của mô hình:* Không, quyền và lợi ích của người sở hữu cổ phiếu không bị ảnh hưởng dù cổ phiếu có sai sót về nội dung hoặc hình thức.

**Cờ tự động:** trùng từ cao (87%)

**Gold: 59/2020/QH14 Điều 121 khoản 2**

> Trường hợp có sai sót trong nội dung và hình thức cổ phiếu do công ty phát hành thì quyền và lợi ích của người sở hữu cổ phiếu đó không bị ảnh hưởng. Người đại diện theo pháp luật của công ty chịu trách nhiệm về thiệt hại do những sai sót đó gây ra.

---
## q531 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Ngân hàng Nhà nước phải thông báo thông tin người đại diện theo pháp luật của tổ chức tín dụng cho cơ quan nào và để làm gì?

*Đáp án nháp của mô hình:* Cần thông báo cho cơ quan đăng ký kinh doanh để cập nhật thông tin vào hệ thống thông tin quốc gia về đăng ký doanh nghiệp.


**Gold: 32/2024/QH15 Điều 11 khoản 3**

> Ngân hàng Nhà nước thông báo người đại diện theo pháp luật của tổ chức tín dụng cho cơ quan đăng ký kinh doanh để cập nhật vào hệ thống thông tin quốc gia về đăng ký doanh nghiệp, hợp tác xã.

---
## q532 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Trong việc tổ chức lễ hội, cộng đồng dân cư có quyền được tham gia như thế nào?

*Đáp án nháp của mô hình:* Cộng đồng có quyền chủ động lựa chọn cách quảng bá lễ hội và quyết định ai trong cộng đồng hoặc bên ngoài được tham gia vào các hoạt động tổ chức và thực hiện trong lễ hội.


**Gold: 45/2024/QH15 Điều 20 khoản 2**

> Bảo đảm quyền của cộng đồng chủ thể trong việc chủ động lựa chọn hình thức quảng bá lễ hội và đối tượng ngoài cộng đồng tiếp cận hay tham gia tổ chức, thực hiện các hoạt động trong lễ hội;

---
## q533 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Hóa chất mới có thể bán và sử dụng trên thị trường khi nào?

*Đáp án nháp của mô hình:* Sau khi được đăng ký với cơ quan nhà nước có thẩm quyền


**Gold: 69/2025/QH15 Điều 20 khoản 1**

> Hóa chất mới chỉ được đưa vào sử dụng, lưu thông trên thị trường sau khi được đăng ký với cơ quan nhà nước có thẩm quyền.

---
## q534 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Nếu một tác phẩm văn học, nghệ thuật hoặc khoa học được sáng tạo bởi hai người hoặc nhiều người cùng nhau thì ai là tác giả của tác phẩm đó?

*Đáp án nháp của mô hình:* Các người đó là đồng tác giả của tác phẩm.


**Gold: 33/2005/QH11 Điều 736 khoản 1**

> Người sáng tạo tác phẩm văn học, nghệ thuật, khoa học (sau đây gọi chung là tác phẩm) là tác giả của tác phẩm đó.
> Trong trường hợp có hai người hoặc nhiều người cùng sáng tạo ra tác phẩm thì những người đó là các đồng tác giả.

---
## q535 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong lĩnh vực khoa học và công nghệ, cơ quan, đơn vị có trách nhiệm gì về thời gian giữ vị trí công tác của người thuộc diện định kỳ chuyển đổi vị trí?

*Đáp án nháp của mô hình:* Cần tiếp tục theo dõi và tính thời gian giữ vị trí công tác để định kỳ chuyển đổi theo thời hạn quy định.


**Gold: 52/2026/TT-BKHCN Điều 6 khoản 3**

> Các cơ quan, tổ chức, đơn vị có trách nhiệm tiếp tục theo dõi, tính thời gian giữ vị trí công tác để định kỳ chuyển đổi theo thời hạn quy định tại Điều 4 Thông tư này.

---
## q536 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Khi chuyển quyền sở hữu cho một di sản tư liệu mà mình đang sở hữu, người đó phải làm gì trước?

*Đáp án nháp của mô hình:* Phải gửi văn bản thông báo đến cơ quan chuyên môn về văn hóa cấp tỉnh nơi đã đăng ký di sản đó về chủ sở hữu mới.


**Gold: 45/2024/QH15 Điều 60 khoản 2**

> Khi chuyển quyền sở hữu di sản tư liệu thuộc sở hữu chung, sở hữu riêng, tổ chức, cá nhân sở hữu di sản tư liệu phải thông báo bằng văn bản đến cơ quan chuyên môn về văn hóa cấp tỉnh nơi đã đăng ký di sản tư liệu về chủ sở hữu mới.

---
## q537 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Người lao động ký hợp đồng từ 3 tháng trở lên, doanh nghiệp trả thu nhập thì phải lập bao nhiêu chứng từ khấu trừ thuế trong năm?

*Đáp án nháp của mô hình:* Chỉ được lập một chứng từ khấu trừ thuế trong suốt một năm tính thuế.


**Gold: 254/2026/NĐ-CP Điều 24 khoản 3**

> Đối với cá nhân ký hợp đồng lao động từ 03 tháng trở lên, tổ chức, cá nhân trả thu nhập chỉ lập một chứng từ khấu trừ thuế trong một năm tính thuế.

---
## q538 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Trong cơ quan, tổ chức, đơn vị nhà nước, ai có quyền quyết định áp dụng hình thức thuê dịch vụ xe ô tô?

*Đáp án nháp của mô hình:* Người đứng đầu cơ quan, tổ chức, đơn vị quyết định việc thuê dịch vụ xe ô tô, đảm bảo tiết kiệm và hiệu quả.


**Gold: 379/2026/NĐ-CP Điều 32 khoản 4**

> 4. Việc thực hiện khoán kinh phí sử dụng xe ô tô, thuê dịch vụ xe ô tô phải phù hợp với tính chất công việc và nguồn kinh phí được phép sử dụng của cơ quan, tổ chức, đơn vị. Cơ quan, người có thẩm quyền quy định tại khoản 3 Điều 9, Điều 34 Nghị định này quyết định việc áp dụng khoán kinh phí sử dụng xe ô tô; người đứng đầu cơ quan, tổ chức, đơn vị quyết định việc áp dụng thuê dịch vụ xe ô tô, bảo đảm tiết kiệm, hiệu quả.

---
## q539 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi tàu biển được cho thuê định hạn, thuyền trưởng có phải nghe theo chỉ thị của người thuê tàu không?

*Đáp án nháp của mô hình:* Có, thuyền trưởng phải thực hiện các chỉ thị của người thuê tàu phù hợp với hợp đồng thuê tàu định hạn.

**Cờ tự động:** trùng từ cao (90%)

**Gold: 95/2015/QH13 Điều 224 khoản 1**

> Chủ tàu hoàn toàn chịu trách nhiệm về các vấn đề liên quan đến thuyền bộ.
> 2. Trong hoạt động khai thác tàu, thuyền trưởng là người đại diện của người thuê tàu và phải thực hiện các chỉ thị của người thuê tàu phù hợp với hợp đồng thuê tàu định hạn.

---
## q540 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Đối với tàu bay vi phạm, việc kiểm tra, xử lý tàu bay, tổ lái, hành khách và hàng hóa được thực hiện theo căn cứ nào?

*Đáp án nháp của mô hình:* Sẽ có kiểm tra và xử lý đối với tàu bay, tổ lái, hành khách, hàng hóa, hành lý và các đối tượng liên quan theo quy định của pháp luật.


**Gold: 222/2026/NĐ-CP Điều 65 khoản 2**

> 2. Việc kiểm tra, xác minh, xử lý đối với tàu bay vi phạm, tổ lái, hành khách, hàng hóa, hành lý và các đối tượng liên quan được thực hiện theo quy định của pháp luật có liên quan.

---
## q541 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong lĩnh vực trật tự, an toàn giao thông đường bộ, nếu Cảnh sát giao thông không đủ điều kiện tự di chuyển phương tiện thì có được thuê tổ chức, cá nhân khác làm không?

*Đáp án nháp của mô hình:* Cảnh sát giao thông sẽ thuê tổ chức hoặc cá nhân thực hiện việc di chuyển phương tiện.


**Gold: 36/2024/QH15 Điều 69 khoản 1**

> Trường hợp không đủ điều kiện thực hiện thì Cảnh sát giao thông được thuê tổ chức, cá nhân thực hiện việc di chuyển phương tiện đó.

---
## q542 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Người đăng tải thông tin trên mạng xã hội có phải chịu trách nhiệm khi nội dung bị thay đổi do lỗi của tổ chức vận hành mạng xã hội không?

*Đáp án nháp của mô hình:* Người đăng tải thông tin không cần phải chịu trách nhiệm nếu nội dung bị thay đổi do lỗi của tổ chức vận hành mạng xã hội.


**Gold: 126/2025/QH15 Điều 30 khoản 2**

> 2. Không phải chịu trách nhiệm đối với những nội dung thông tin bị thay đổi do lỗi của tổ chức vận hành mạng xã hội.

---
## q543 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi hồ sơ của chi nhánh ngân hàng nước ngoài gửi Ngân hàng Nhà nước chưa đầy đủ, hợp lệ thì trong bao lâu Ngân hàng Nhà nước phải yêu cầu bổ sung?

*Đáp án nháp của mô hình:* Ngân hàng Nhà nước sẽ yêu cầu chi nhánh ngân hàng nước ngoài bổ sung và hoàn thiện hồ sơ trong thời hạn 05 ngày làm việc kể từ ngày nhận được hồ sơ.


**Gold: 52/2026/TT-NHNN Điều 8 khoản 1**

> Trường hợp hồ sơ chưa đầy đủ, hợp lệ, trong thời hạn 05 ngày làm việc kể từ ngày nhận được hồ sơ, Ngân hàng Nhà nước có văn bản yêu cầu chi nhánh ngân hàng nước ngoài bổ sung, hoàn thiện hồ sơ.

---
## q544 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Trong một vụ án, một luật sư có thể bào chữa cho bao nhiêu người bị buộc tội nếu quyền lợi của họ không mâu thuẫn nhau?

*Đáp án nháp của mô hình:* Một luật sư có thể bào chữa cho nhiều người bị buộc tội nếu quyền và lợi ích của họ không đối lập nhau.


**Gold: 101/2015/QH13 Điều 72 khoản 5**

> Một người bào chữa có thể bào chữa cho nhiều người bị buộc tội trong cùng vụ án nếu quyền và lợi ích của họ không đối lập nhau. Nhiều người bào chữa có thể bào chữa cho một người bị buộc tội.

---
## q545 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi doanh nghiệp gửi thông tin công bố lên Sở giao dịch chứng khoán, thì Sở có phải xác nhận hoặc đảm bảo cho đợt chào bán trái phiếu của doanh nghiệp không?

*Đáp án nháp của mô hình:* Không, việc Sở giao dịch chứng khoán tiếp nhận thông tin không có nghĩa là Sở xác nhận hay đảm bảo cho đợt chào bán trái phiếu của doanh nghiệp.


**Gold: 200/2026/NĐ-CP Điều 35 khoản 2**

> Việc Sở giao dịch chứng khoán tiếp nhận nội dung công bố thông tin của doanh nghiệp phát hành không hàm ý Sở giao dịch chứng khoán xác nhận và đảm bảo cho đợt chào bán trái phiếu của doanh nghiệp.

---
## q546 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Nếu một dự án xây dựng đã có dự toán được phê duyệt trước ngày 1 tháng 7 năm 2026 thì có cần phải duyệt lại dự toán không?

*Đáp án nháp của mô hình:* Không cần phải duyệt lại dự toán nếu đã được phê duyệt trước ngày 1 tháng 7 năm 2026.


**Gold: 206/2026/NĐ-CP Điều 36 khoản 2**

> 2. Dự toán xây dựng đã được phê duyệt trước ngày 01 tháng 7 năm 2026 thì không phải phê duyệt lại, các hoạt động quản lý chi phí đầu tư xây dựng tiếp theo chưa được thực hiện thì thực hiện theo quy định của Nghị định này.

---
## q547 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Nếu trong quá trình thực hiện có vướng mắc, người dân hoặc doanh nghiệp có thể phản ánh ra đâu để được hỗ trợ?

*Đáp án nháp của mô hình:* Có thể phản ánh về Bộ qua Cục Pháp chế và cải cách hành chính, tư pháp để được hướng dẫn kịp thời.


**Gold: 147/2026/TT-BCA Điều 21 khoản 3**

> Trong quá trình thực hiện Thông tư, nếu có khó khăn, vướng mắc, phản ánh về Bộ (qua Cục Pháp chế và cải cách hành chính, tư pháp) để kịp thời hướng dẫn./.

---
## q548 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: GIỮ
Câu hỏi: Trong doanh nghiệp, để một quyết định của Ban kiểm soát được thông qua thì cần điều kiện gì?

*Đáp án nháp của mô hình:* Cần có đa số thành viên tham dự họp đồng ý


**Gold: 59/2020/QH14 Điều 106 khoản 4**

> Quyết định của Ban kiểm soát được thông qua khi có đa số thành viên dự họp tán thành.

---
## q549 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong đào tạo lái xe quân sự, giáo viên dạy kỹ thuật lái xe và thực hành lái xe phải đáp ứng những điều kiện gì?

*Đáp án nháp của mô hình:* Giáo viên phải có giấy phép lái xe quân sự còn hạn, hạng xe tương đương hoặc cao hơn so với xe đào tạo, có ít nhất 03 năm kinh nghiệm lái xe, đã qua tập huấn về nghiệp vụ dạy lái xe và được cấp giấy phép dạy lái xe.


**Gold: 131/2026/TT-BQP Điều 13 khoản 2**

> Giáo viên dạy pháp luật giao thông đường bộ phải có Giấy phép lái xe quân sự còn thời hạn.
> 3. Giáo viên dạy kỹ thuật lái xe, thực hành lái xe phải có Giấy phép lái xe quân sự tương đương hoặc cao hơn hạng xe đào tạo; có thời gian lái xe từ 03 năm trở lên; đã qua tập huấn về nghiệp vụ dạy thực hành lái xe và được cấp giấy phép dạy lái xe.

---
## q550 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Trong quản lý viên chức, việc xây dựng và cập nhật dữ liệu hồ sơ điện tử của viên chức vào Cơ sở dữ liệu quốc gia được bộ chủ trì phối hợp với những cơ quan nào?

*Đáp án nháp của mô hình:* Cần phối hợp với các Bộ quản lý ngành, lĩnh vực và Ủy ban nhân dân các tỉnh, thành phố để xây dựng, quản lý và cập nhật dữ liệu hồ sơ điện tử của viên chức vào Cơ sở dữ liệu quốc gia về cán bộ, công chức, viên chức.


**Gold: 259/2026/NĐ-CP Điều 56 khoản 4**

> 4. Chủ trì, phối hợp với các Bộ quản lý ngành, lĩnh vực, Ủy ban nhân dân các tỉnh, thành phố trực thuộc trung ương xây dựng, quản lý, khai thác sử dụng dữ liệu hồ sơ điện tử của viên chức theo quy định của pháp luật; cập nhật, đồng bộ dữ liệu, hồ sơ điện tử viên chức vào Cơ sở dữ liệu quốc gia về cán bộ, công chức, viên chức.

---
## q551 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Thư viện chuyên ngành ở Việt Nam bao gồm những loại thư viện nào?

*Đáp án nháp của mô hình:* Thư viện của cơ quan nhà nước, tổ chức khoa học và công nghệ, tổ chức chính trị, tổ chức chính trị - xã hội, tổ chức xã hội, tổ chức xã hội - nghề nghiệp và tổ chức kinh tế.


**Gold: 46/2019/QH14 Điều 12 khoản 1**

> Thư viện chuyên ngành gồm thư viện của cơ quan nhà nước; thư viện của tổ chức khoa học và công nghệ; thư viện của tổ chức chính trị, tổ chức chính trị - xã hội, tổ chức xã hội, tổ chức xã hội - nghề nghiệp; thư viện của tổ chức kinh tế.

---
## q552 · don_gian · khoan

Trạng thái: GIỮ
Câu hỏi: Khi huy động lực lượng bảo vệ an ninh mạng, cần căn cứ vào những yếu tố nào?

*Đáp án nháp của mô hình:* Cần căn cứ vào yêu cầu, tính chất nhiệm vụ, mức độ rủi ro, yêu cầu bảo mật, kết quả thực hiện nhiệm vụ và khả năng cân đối nguồn lực.


**Gold: 329/2026/NĐ-CP Điều 3 khoản 2**

> 2. Việc huy động, phối hợp lực lượng, áp dụng chính sách đãi ngộ, thu hút nhân tài phải căn cứ vào yêu cầu, tính chất nhiệm vụ, mức độ rủi ro, yêu cầu bảo mật, kết quả thực hiện nhiệm vụ và khả năng cân đối nguồn lực.

---
## q553 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu một cơ quan báo chí bị thu hồi giấy phép hoạt động, thì sau bao lâu mới có thể xin cấp lại giấy phép?

*Đáp án nháp của mô hình:* Sau 03 năm kể từ ngày quyết định thu hồi có hiệu lực pháp luật.


**Gold: 126/2025/QH15 Điều 19 khoản 4**

> Trường hợp bị thu hồi giấy phép theo quy định tại điểm c khoản 1 Điều này thì việc cấp lại giấy phép hoạt động báo chí chỉ được thực hiện sau thời hạn 03 năm kể từ ngày quyết định thu hồi có hiệu lực pháp luật.
> 5. Chính phủ quy định chi tiết khoản 1 Điều này.

---
## q554 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: DỰ PHÒNG
Câu hỏi: Trong lực lượng Công an, việc nâng cao trình độ chuyên môn, nghiệp vụ cho cán bộ, chiến sĩ làm việc tại Bộ phận Tiếp nhận và trả kết quả tập trung các cấp được thực hiện như thế nào?

*Đáp án nháp của mô hình:* Có, đã phối hợp với các cơ quan liên quan để tổ chức tập huấn, bồi dưỡng nâng cao trình độ chuyên môn, nghiệp vụ cho cán bộ, chiến sĩ làm việc tại các cấp Bộ phận Tiếp nhận và trả kết quả tập trung Công an.

**Cờ tự động:** trùng từ cao (88%)

**Gold: 147/2026/TT-BCA Điều 6 khoản 5**

> Phối hợp với cơ quan, đơn vị liên quan để tổ chức tập huấn, bồi dưỡng nâng cao trình độ chuyên môn, nghiệp vụ cho cán bộ, chiến sĩ làm việc tại Bộ phận Tiếp nhận và trả kết quả tập trung Công an các cấp.

---
## q555 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Kinh phí ngân sách trung ương để thực hiện chính sách đối với người có uy tín trong vùng đồng bào dân tộc thiểu số được bố trí trong dự toán của những cơ quan, địa phương nào?

*Đáp án nháp của mô hình:* Địa phương sẽ được bố trí kinh phí từ dự toán chi ngân sách nhà nước hằng năm để thực hiện các hoạt động về người có uy tín trong vùng dân tộc thiểu số, nếu chưa tự cân đối được ngân sách.


**Gold: 307/2026/NĐ-CP Điều 14 khoản 2**

> Bố trí kinh phí trong dự toán chi ngân sách nhà nước hằng năm của Bộ Dân tộc và Tôn giáo, Hội đồng Dân tộc của Quốc hội, các cơ quan trung ương liên quan, các địa phương chưa tự cân đối được ngân sách để thực hiện các nội dung, nhiệm vụ được giao quy định tại Nghị định này.
> 3. Ngân sách địa phương

---
## q556 · don_gian · khoan

Trạng thái: DỰ PHÒNG
Câu hỏi: Trong tố tụng dân sự, khi Hội đồng xét xử quyết định hoãn phiên tòa sơ thẩm thì thời gian hoãn tối đa là bao lâu?

*Đáp án nháp của mô hình:* Tối đa là 30 ngày, kể từ ngày ra quyết định hoãn.


**Gold: 24/2004/QH11 Điều 208 khoản 1**

> 1. Trong trường hợp Hội đồng xét xử quyết định hoãn phiên toà theo quy định tại khoản 2 Điều 51, khoản 2 Điều 72 và các điều 199, 200, 201, 203, 204, 205, 206, 207, 215 và khoản 4 Điều 230 của Bộ luật này thì thời hạn hoãn phiên toà sơ thẩm không quá ba mươi ngày, kể từ ngày ra quyết định hoãn phiên toà.

---
## q557 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Khi xuất khẩu hoặc nhập khẩu kim cương thô, người kinh doanh cần chịu trách nhiệm gì trước pháp luật?

*Đáp án nháp của mô hình:* Phải chịu trách nhiệm về tính chính xác và trung thực của các hồ sơ, tài liệu nộp và xuất trình cho cơ quan có thẩm quyền.


**Gold: 48/2026/TT-BCT Điều 17 khoản 1**

> Thương nhân xuất khẩu, nhập khẩu kim cương thô theo Quy chế Chứng nhận KP có trách nhiệm:
> a) Chịu trách nhiệm trước pháp luật về tính chính xác, trung thực của hồ sơ và tài liệu nộp, xuất trình cho cơ quan có thẩm quyền.

---
## q558 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: DỰ PHÒNG
Câu hỏi: Đối với doanh nghiệp nhà nước, ai là người trực tiếp thực hiện việc công bố thông tin của doanh nghiệp?

*Đáp án nháp của mô hình:* Người đại diện theo pháp luật hoặc người được ủy quyền có trách nhiệm công bố thông tin của doanh nghiệp.


**Gold: 59/2020/QH14 Điều 109 khoản 4**

> Người đại diện theo pháp luật hoặc người được ủy quyền công bố thông tin thực hiện công bố thông tin.

---
## q559 · don_gian · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Khi Hội đồng quản trị công ty cổ phần thông qua nghị quyết trái pháp luật hoặc trái Điều lệ gây thiệt hại, cổ đông có quyền yêu cầu Tòa án làm gì?

*Đáp án nháp của mô hình:* Cổ đông có quyền yêu cầu tòa án đình chỉ hoặc hủy bỏ nghị quyết đó.


**Gold: 59/2020/QH14 Điều 153 khoản 4**

> Trường hợp này, cổ đông của công ty có quyền yêu cầu Tòa án đình chỉ thực hiện hoặc hủy bỏ nghị quyết, quyết định nói trên.

---
## q560 · don_gian · đầu khoản/điểm (không trung lập: span bắt đầu ngay đầu khoản hoặc điểm)

Trạng thái: DỰ PHÒNG
Câu hỏi: Nếu tòa án nước ngoài hạn chế quyền tố tụng dân sự của công dân, tổ chức Việt Nam thì Nhà nước Việt Nam có thể hạn chế lại quyền tố tụng của công dân, tổ chức nước đó không?

*Đáp án nháp của mô hình:* Có, Việt Nam có thể hạn chế quyền tố tụng dân sự của công dân và tổ chức nước ngoài nếu nước đó đã hạn chế quyền tố tụng của người Việt Nam.


**Gold: 24/2004/QH11 Điều 406 khoản 3**

> Nhà nước Việt Nam có thể áp dụng nguyên tắc có đi có lại để hạn chế quyền tố tụng dân sự tương ứng của công dân nước ngoài, cơ quan, tổ chức nước ngoài mà Toà án của nước đó đã hạn chế quyền tố tụng đối với công dân, cơ quan, tổ chức Việt Nam.

---
## q561 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi một bên cung cấp dữ liệu theo hợp đồng và được bên mua xác nhận, thì thời gian lưu trữ hồ sơ giao dịch này phải là bao lâu?

*Đáp án nháp của mô hình:* Thời gian lưu trữ hồ sơ giao dịch tối thiểu là 10 năm kể từ ngày giao dịch được hoàn thành, trừ trường hợp pháp luật có quy định khác.


**Gold: 314/2026/NĐ-CP Điều 25 khoản 1 điểm b — QUY TẮC**

> Việc giao được xác định hoàn thành khi dữ liệu, sản phẩm, dịch vụ về dữ liệu được cung cấp đúng mô tả, khối lượng, phạm vi quyền khai thác, sử dụng và yêu cầu về chất lượng, kỹ thuật, mức độ cung cấp dịch vụ theo hợp đồng; đồng thời được Bên mua xác nhận hoặc hết thời hạn phản hồi mà Bên mua không có ý kiến.

**Gold: 314/2026/NĐ-CP Điều 25 khoản 3 điểm d — NGOẠI LỆ**

> Thời hạn lưu trữ thông tin, hồ sơ, nhật ký phục vụ truy vết giao dịch tối thiểu là 10 năm kể từ ngày giao dịch được hoàn thành, trừ trường hợp pháp luật có quy định khác.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Thời hạn lưu trữ thông tin, hồ sơ, nhật ký phục vụ truy vết giao dịch tối thiểu là 10 năm kể từ ngày giao dịch được hoàn thành, trừ trường hợp pháp luật có quy định khác.

---
## q562 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Công ty cổ phần có được bán cổ phần thấp hơn giá thị trường khi bán lần đầu cho người không phải cổ đông sáng lập hoặc bán cho người môi giới, bảo lãnh không, và cần điều kiện gì?

*Đáp án nháp của mô hình:* Có được, nhưng phải có sự chấp thuận của Đại hội đồng cổ đông về tỷ lệ chiết khấu, vì đây là trường hợp ngoại lệ được quy định trong luật.


**Gold: 59/2020/QH14 Điều 126 khoản 1 — QUY TẮC**

> 1. Cổ phần bán lần đầu tiên cho những người không phải là cổ đông sáng lập;

**Gold: 59/2020/QH14 Điều 126 khoản 3 — NGOẠI LỆ**

> 3. Cổ phần bán cho người môi giới hoặc người bảo lãnh; trường hợp này, số chiết khấu hoặc tỷ lệ chiết khấu cụ thể phải được sự chấp thuận của Đại hội đồng cổ đông, trừ trường hợp Điều lệ công ty quy định khác;

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* trường hợp này, số chiết khấu hoặc tỷ lệ chiết khấu cụ thể phải được sự chấp thuận của Đại hội đồng cổ đông, trừ trường hợp Điều lệ công ty quy định khác;

---
## q563 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Quỹ đầu tư mạo hiểm quốc gia được nhận những nguồn vốn nào ngoài vốn điều lệ và có phải bảo toàn vốn theo từng năm tài chính, từng dự án không?

*Đáp án nháp của mô hình:* Có, Quỹ được nhận tài trợ và vốn hợp pháp khác mà không cần tăng vốn điều lệ theo quy định chung, tuy nhiên không áp dụng yêu cầu bảo toàn vốn theo từng năm tài chính hoặc từng dự án cụ thể, do đó không cần tuân thủ bảo toàn vốn trong các dự án.


**Gold: 93/2025/QH15 Điều 40 khoản 1 — QUY TẮC**

> Quỹ đầu tư mạo hiểm quốc gia được cấp vốn điều lệ từ ngân sách nhà nước và được quyền nhận tài trợ, viện trợ và nguồn vốn hợp pháp khác mà không làm tăng vốn điều lệ của Quỹ.

**Gold: 93/2025/QH15 Điều 40 khoản 3 — NGOẠI LỆ**

> Quỹ không áp dụng yêu cầu bảo toàn vốn theo từng năm tài chính, theo từng dự án, nhiệm vụ cụ thể.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Quỹ không áp dụng yêu cầu bảo toàn vốn theo từng năm tài chính, theo từng dự án, nhiệm vụ cụ thể.

---
## q564 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Doanh nghiệp có thể thanh toán lãi, gốc trái phiếu cho người sở hữu bằng tài sản khác không, nếu tài sản đó không phải là chứng khoán đã đăng ký tại Tổng công ty lưu ký và bù trừ chứng khoán Việt Nam?

*Đáp án nháp của mô hình:* Có, doanh nghiệp có thể thanh toán bằng tài sản khác nếu được người sở hữu trái phiếu chấp thuận, nhưng phải tuân thủ quy định pháp luật dân sự và ngành nghề có liên quan, đồng thời phải công bố thông tin bất thường và chịu trách nhiệm về tình trạng pháp lý của tài sản đó. Trường hợp tài sản không phải là chứng khoán đã đăng ký, việc thanh toán được thực hiện theo thỏa thuận giữa doanh nghiệp và người sở hữu trái phiếu.

**Cờ tự động:** trùng từ cao (91%)

**Gold: 200/2026/NĐ-CP Điều 22 khoản 4 — QUY TẮC**

> 4. Đối với trái phiếu chào bán tại thị trường trong nước, trường hợp doanh nghiệp phát hành không thể thanh toán đầy đủ, đúng hạn lãi, gốc trái phiếu bằng đồng Việt Nam theo phương án phát hành đã công bố cho nhà đầu tư theo quy định tại Điều 10 Nghị định này, doanh nghiệp có thể đàm phán với người sở hữu trái phiếu để thanh toán lãi, gốc trái phiếu đến hạn bằng tài sản khác theo các nguyên tắc sau:
> a) Tuân thủ quy định của pháp luật dân sự và pháp luật có liên quan. Đối với ngành, nghề đầu tư kinh doanh có điều kiện thì còn phải tuân thủ quy định của pháp luật về ngành, nghề đầu tư kinh doanh có điều kiện đó;
> b) Phải được người sở hữu trái phiếu chấp thuận;
> c) Doanh nghiệp phát hành phải công bố thông tin bất thường và chịu hoàn toàn trách nhiệm về tình trạng pháp lý của tài sản sử dụng để thanh toán lãi, gốc trái phiếu theo quy định của pháp luật.

**Gold: 200/2026/NĐ-CP Điều 22 khoản 5 — NGOẠI LỆ**

> 5. Trường hợp doanh nghiệp phát hành thanh toán lãi, gốc trái phiếu đến hạn cho người sở hữu trái phiếu bằng tài sản khác theo quy định tại khoản 4 Điều này:
> a) Đối với tài sản dùng để thanh toán là chứng khoán đã đăng ký tại Tổng công ty lưu ký và bù trừ chứng khoán Việt Nam, việc thanh toán được thực hiện thông qua hệ thống của Tổng công ty lưu ký và bù trừ chứng khoán Việt Nam;
> b) Đối với tài sản dùng để thanh toán không phải là chứng khoán đã đăng ký tại Tổng công ty lưu ký và bù trừ chứng khoán Việt Nam, việc thanh toán được thực hiện theo thỏa thuận giữa doanh nghiệp phát hành và người sở hữu trái phiếu. Doanh nghiệp phát hành phải chịu hoàn toàn trách nhiệm về việc thanh toán cho người sở hữu trái phiếu theo đúng quy định pháp luật.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* b) Đối với tài sản dùng để thanh toán không phải là chứng khoán đã đăng ký tại Tổng công ty lưu ký và bù trừ chứng khoán Việt Nam, việc thanh toán được thực hiện theo thỏa thuận giữa doanh nghiệp phát hành và người sở hữu trái phiếu.

---
## q565 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong công ty cổ phần, nhiệm kỳ của Kiểm soát viên tối đa bao lâu, có được bầu lại nhiều lần không, và Trưởng Ban kiểm soát phải đáp ứng yêu cầu gì về bằng cấp?

*Đáp án nháp của mô hình:* Có thể bầu lại nhiều nhiệm kỳ, nhưng chỉ áp dụng nếu người được bầu có bằng đại học trong các chuyên ngành liên quan; nếu không có bằng trong các chuyên ngành đó, thì phải tuân theo quy định trong Điều lệ công ty, có thể cao hơn.

**Cờ tự động:** trùng từ cao (85%)

**Gold: 59/2020/QH14 Điều 168 khoản 1 — QUY TẮC**

> Nhiệm kỳ của Kiểm soát viên không quá 05 năm và có thể được bầu lại với số nhiệm kỳ không hạn chế.

**Gold: 59/2020/QH14 Điều 168 khoản 2 — NGOẠI LỆ**

> Trưởng Ban kiểm soát phải có bằng tốt nghiệp đại học trở lên thuộc một trong các chuyên ngành kinh tế, tài chính, kế toán, kiểm toán, luật, quản trị kinh doanh hoặc chuyên ngành có liên quan đến hoạt động kinh doanh của doanh nghiệp, trừ trường hợp Điều lệ công ty có quy định tiêu chuẩn khác cao hơn.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trưởng Ban kiểm soát phải có bằng tốt nghiệp đại học trở lên thuộc một trong các chuyên ngành kinh tế, tài chính, kế toán, kiểm toán, luật, quản trị kinh doanh hoặc chuyên ngành có liên quan đến hoạt động kinh doanh của doanh nghiệp, trừ trường hợp Điều lệ công ty có quy định tiêu chuẩn khác cao hơn.

---
## q566 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Nếu một người giết người nhưng không thuộc các trường hợp nghiêm trọng nêu trong quy định về tội giết người, thì sẽ bị xử lý như thế nào?

*Đáp án nháp của mô hình:* Người đó sẽ bị phạt tù từ 7 năm đến 15 năm nếu không thuộc các trường hợp quy định trong quy định về tội giết người nghiêm trọng, tức là không phải bị tù chung thân hoặc tử hình, mà mức phạt thấp hơn, trong khi nếu có thuộc các trường hợp như giết 2 người trở lên, giết người dưới 16 tuổi, giết người đang thi hành công vụ, v.v., thì sẽ bị phạt tù từ 12 năm đến 20 năm, tù chung thân hoặc tử hình.


**Gold: 100/2015/QH13 Điều 123 khoản 1 — QUY TẮC**

> 1. Người nào giết người thuộc một trong các trường hợp sau đây, thì bị phạt tù từ 12 năm đến 20 năm, tù chung thân hoặc tử hình:
> a) Giết 02 người trở lên;
> b) Giết người dưới 16 tuổi;
> c) Giết phụ nữ mà biết là có thai;
> d) Giết người đang thi hành công vụ hoặc vì lý do công vụ của nạn nhân;
> đ) Giết ông, bà, cha, mẹ, người nuôi dưỡng, thầy giáo, cô giáo của mình;
> e) Giết người mà liền trước đó hoặc ngay sau đó lại thực hiện một tội phạm rất nghiêm trọng hoặc tội phạm đặc biệt nghiêm trọng;
> g) Để thực hiện hoặc che giấu tội phạm khác;
> h) Để lấy bộ phận cơ thể của nạn nhân;
> i) Thực hiện tội phạm một cách man rợ;
> k) Bằng cách lợi dụng nghề nghiệp;
> l) Bằng phương pháp có khả năng làm chết nhiều người;
> m) Thuê giết người hoặc giết người thuê;
> n) Có tính chất côn đồ;
> o) Có tổ chức;
> p) Tái phạm nguy hiểm;
> q) Vì động cơ đê hèn.

**Gold: 100/2015/QH13 Điều 123 khoản 2 — NGOẠI LỆ**

> 2. Phạm tội không thuộc các trường hợp quy định tại khoản 1 Điều này, thì bị phạt tù từ 07 năm đến 15 năm.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Phạm tội không thuộc các trường hợp quy định tại khoản 1 Điều này, thì bị phạt tù từ 07 năm đến 15 năm.

---
## q567 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Số lượng thành viên Ban kiểm soát của quỹ tín dụng nhân dân do đâu quy định, và nếu Ban kiểm soát không đủ số thành viên tối thiểu thì phải bầu bổ sung trong thời hạn bao lâu?

*Đáp án nháp của mô hình:* Có, nếu không đủ số thành viên Ban kiểm soát, quỹ tín dụng nhân dân phải bầu bổ sung trong vòng 90 ngày kể từ ngày không đủ số thành viên tối thiểu, nhưng chỉ áp dụng trong trường hợp không đạt số lượng tối thiểu theo quy định.


**Gold: 32/2024/QH15 Điều 91 khoản 1 — QUY TẮC**

> Số lượng thành viên Ban kiểm soát của quỹ tín dụng nhân dân phải phù hợp với quy mô hoạt động và thực hiện theo quy định của Thống đốc Ngân hàng Nhà nước.

**Gold: 32/2024/QH15 Điều 91 khoản 3 — NGOẠI LỆ**

> Trường hợp Ban kiểm soát không có đủ số thành viên tối thiểu theo quy định tại khoản 1 Điều này, trong thời hạn 90 ngày kể từ ngày không đủ số thành viên tối thiểu, ngân hàng hợp tác xã, quỹ tín dụng nhân dân phải bầu bổ sung, bảo đảm số thành viên tối thiểu, trừ trường hợp quy định tại khoản 5 Điều 166 của Luật này.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trường hợp Ban kiểm soát không có đủ số thành viên tối thiểu theo quy định tại khoản 1 Điều này, trong thời hạn 90 ngày kể từ ngày không đủ số thành viên tối thiểu, ngân hàng hợp tác xã, quỹ tín dụng nhân dân phải bầu bổ sung, bảo đảm số thành viên tối thiểu, trừ trường hợp quy định tại khoản 5 Điều 166 của Luật này.

---
## q568 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Phụ cấp công vụ của cán bộ, công chức được chi trả thế nào, có dùng để tính đóng bảo hiểm xã hội không, và thời gian đi công tác nước ngoài có được tính hưởng phụ cấp này không?

*Đáp án nháp của mô hình:* Cán bộ công chức được hưởng phụ cấp công vụ cùng kỳ lương hàng tháng, nhưng thời gian đi công tác ở nước ngoài không được tính hưởng phụ cấp, theo quy định ngoại lệ.


**Gold: 381/2026/NĐ-CP Điều 4 khoản 1 — QUY TẮC**

> 1. Phụ cấp công vụ được chi trả cùng kỳ lương hàng tháng và không dùng để tính đóng, hưởng bảo hiểm xã hội, bảo hiểm y tế.

**Gold: 381/2026/NĐ-CP Điều 4 khoản 2 — NGOẠI LỆ**

> 2. Thời gian không được tính hưởng phụ cấp công vụ, bao gồm:
> a) Thời gian đi công tác, làm việc học tập ở nước ngoài được hưởng 40% tiền lương theo quy định tại khoản 4 Điều 8 Nghị định số 204/2004/NĐ-CP ngày 14 tháng 12 năm 2004 của Chính phủ về chế độ tiền lương đối với cán bộ, công chức, viên chức và lực lượng vũ trang;
> b) Thời gian nghỉ việc không hưởng lương liên tục từ 01 tháng trở lên;
> c) Thời gian nghỉ việc hưởng trợ cấp bảo hiểm xã hội theo quy định của pháp luật về bảo hiểm xã hội;
> d) Thời gian bị tạm đình chỉ công tác hoặc bị tạm giữ, tạm giam.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Thời gian không được tính hưởng phụ cấp công vụ, bao gồm:

---
## q569 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Địa điểm họp Đại hội đồng cổ đông được xác định thế nào, và Hội đồng quản trị được gia hạn họp Đại hội đồng cổ đông thường niên tối đa bao lâu?

*Đáp án nháp của mô hình:* Đại hội đồng cổ đông có thể họp bất thường và địa điểm họp phải nằm trên lãnh thổ Việt Nam, nhưng nếu Điều lệ công ty quy định khác, Hội đồng quản trị có thể quyết định gia hạn họp thường niên không quá 6 tháng kể từ ngày kết thúc năm tài chính.


**Gold: 59/2020/QH14 Điều 139 khoản 1 — QUY TẮC**

> Ngoài cuộc họp thường niên, Đại hội đồng cổ đông có thể họp bất thường. Địa điểm họp Đại hội đồng cổ đông được xác định là nơi chủ tọa tham dự họp và phải ở trên lãnh thổ Việt Nam.

**Gold: 59/2020/QH14 Điều 139 khoản 2 — NGOẠI LỆ**

> Trừ trường hợp Điều lệ công ty có quy định khác, Hội đồng quản trị quyết định gia hạn họp Đại hội đồng cổ đông thường niên trong trường hợp cần thiết, nhưng không quá 06 tháng kể từ ngày kết thúc năm tài chính.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trừ trường hợp Điều lệ công ty có quy định khác, Hội đồng quản trị quyết định gia hạn họp Đại hội đồng cổ đông thường niên trong trường hợp cần thiết, nhưng không quá 06 tháng kể từ ngày kết thúc năm tài chính.

---
## q570 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Trong tố tụng hình sự, ai có thẩm quyền giám đốc thẩm bản án đã có hiệu lực của tòa án cấp tỉnh, cấp huyện và của Tòa án quân sự cấp quân khu, và phiên giám đốc thẩm của Tòa án quân sự trung ương cần những điều kiện gì?

*Đáp án nháp của mô hình:* Có được xét xử giám đốc thẩm nếu bản án bị kháng nghị, nhưng chỉ áp dụng với Tòa án quân sự, và phải có ít nhất hai phần ba số thành viên của Ủy ban Thẩm phán Tòa án quân sự trung ương tham gia, do Chánh án làm chủ tọa. Nếu không quá nửa số thành viên biểu quyết tán thành thì phải hoãn phiên tòa và sau 30 ngày phải tổ chức phiên tòa xét xử lại.


**Gold: 101/2015/QH13 Điều 382 khoản 1 — QUY TẮC**

> 1. Ủy ban Thẩm phán Tòa án nhân dân cấp cao giám đốc thẩm bằng Hội đồng xét xử gồm ba Thẩm phán đối với bản án, quyết định đã có hiệu lực pháp luật của Tòa án nhân dân cấp tỉnh, Tòa án nhân dân cấp huyện trong phạm vi thẩm quyền theo lãnh thổ bị kháng nghị.

**Gold: 101/2015/QH13 Điều 382 khoản 3 — NGOẠI LỆ**

> 3. Ủy ban Thẩm phán Tòa án quân sự trung ương giám đốc thẩm đối với bản án, quyết định đã có hiệu lực pháp luật của Tòa án quân sự cấp quân khu, Tòa án quân sự khu vực bị kháng nghị. Khi xét xử giám đốc thẩm thì phải có ít nhất hai phần ba tổng số thành viên của Ủy ban Thẩm phán Tòa án quân sự trung ương tham gia, do Chánh án Tòa án quân sự trung ương làm chủ tọa phiên tòa. Quyết định của Ủy ban Thẩm phán phải được quá nửa tổng số thành viên biểu quyết tán thành; nếu không được quá nửa số thành viên của Ủy ban Thẩm phán tán thành thì phải hoãn phiên tòa. Trong thời hạn 30 ngày kể từ ngày ra quyết định hoãn phiên tòa thì Ủy ban Thẩm phán phải mở phiên tòa xét xử lại vụ án.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* nếu không được quá nửa số thành viên của Ủy ban Thẩm phán tán thành thì phải hoãn phiên tòa.

---
## q571 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong vận chuyển hàng hóa bằng đường biển, mẫu vận đơn do doanh nghiệp phát hành phải gửi lưu ở đâu, và giấy gửi hàng đường biển có được chuyển nhượng không?

*Đáp án nháp của mô hình:* Doanh nghiệp được phát hành vận đơn suốt đường biển và phải gửi, lưu tại cơ quan quản lý nhà nước, nhưng giấy gửi hàng đường biển không được chuyển nhượng.


**Gold: 95/2015/QH13 Điều 148 khoản 1 — QUY TẮC**

> Mẫu vận đơn, vận đơn suốt đường biển do doanh nghiệp phát hành và phải được gửi, lưu tại cơ quan quản lý nhà nước chuyên ngành hàng hải.

**Gold: 95/2015/QH13 Điều 148 khoản 4 — NGOẠI LỆ**

> Giấy gửi hàng đường biển không được chuyển nhượng.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Giấy gửi hàng đường biển không được chuyển nhượng.

---
## q572 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Hồ sơ phát hành trái phiếu doanh nghiệp ra thị trường nước ngoài cần có tài liệu gì về việc phê duyệt phương án phát hành và về đăng ký chào bán tại nước sở tại?

*Đáp án nháp của mô hình:* Doanh nghiệp có thể không cần đăng ký với cơ quan có thẩm quyền khi phát hành trái phiếu nếu thuộc trường hợp ngoại lệ được quy định, cụ thể là khi doanh nghiệp được tư vấn pháp lý từ công ty luật quốc tế và không cần đăng ký với cơ quan có thẩm quyền tại thị trường phát hành, nhưng vẫn phải tuân thủ quy định phê duyệt phương án phát hành từ cấp có thẩm quyền.


**Gold: 200/2026/NĐ-CP Điều 24 khoản 1 — QUY TẮC**

> 1. Phương án phát hành trái phiếu được cấp có thẩm quyền phê duyệt, chấp thuận theo quy định tại khoản 2 Điều 10 Nghị định này và Quyết định phê duyệt, chấp thuận phương án phát hành trái phiếu của cấp có thẩm quyền.

**Gold: 200/2026/NĐ-CP Điều 24 khoản 6 — NGOẠI LỆ**

> 6. Hồ sơ đăng ký chào bán với cơ quan có thẩm quyền tại thị trường phát hành hoặc ý kiến pháp lý của công ty tư vấn luật quốc tế về việc doanh nghiệp không phải đăng ký với cơ quan có thẩm quyền nước sở tại khi phát hành trái phiếu.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Hồ sơ đăng ký chào bán với cơ quan có thẩm quyền tại thị trường phát hành hoặc ý kiến pháp lý của công ty tư vấn luật quốc tế về việc doanh nghiệp không phải đăng ký với cơ quan có thẩm quyền nước sở tại khi phát hành trái phiếu.

---
## q573 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong tố tụng dân sự, bản án được căn cứ vào đâu, và các thành viên Hội đồng xét xử có bắt buộc phải xét xử vụ án từ đầu đến khi kết thúc không?

*Đáp án nháp của mô hình:* Bản án chỉ được căn cứ vào kết quả tranh tụng, việc hỏi tại phiên toà và các chứng cứ đã được xem xét tại phiên toà. Tuy nhiên, nếu một thành viên của Hội đồng xét xử phải nghỉ do lý do cá nhân, thì vụ án vẫn sẽ được xét xử tiếp tục, nhưng chỉ được xét xử khi các thành viên khác đảm nhận nhiệm vụ, và không được phép thay đổi quy trình xét xử nếu không có quy định ngoại lệ.


**Gold: 24/2004/QH11 Điều 197 khoản 1 — QUY TẮC**

> Bản án chỉ được căn cứ vào kết quả tranh tụng, việc hỏi tại phiên toà và các chứng cứ đã được xem xét, kiểm tra tại phiên toà.

**Gold: 24/2004/QH11 Điều 197 khoản 2 — NGOẠI LỆ**

> Các thành viên của Hội đồng xét xử phải xét xử vụ án từ khi bắt đầu cho đến khi kết thúc, trừ trường hợp quy định tại khoản 1 Điều 198 của Bộ luật này.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Các thành viên của Hội đồng xét xử phải xét xử vụ án từ khi bắt đầu cho đến khi kết thúc, trừ trường hợp quy định tại khoản 1 Điều 198 của Bộ luật này.

---
## q574 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Theo luật về tổ chức tín dụng, công ty con của một tổ chức tín dụng có được mua cổ phần của chính tổ chức tín dụng đó không, và tổ chức tín dụng là công ty con của công ty kiểm soát có được góp vốn vào công ty khác cùng công ty kiểm soát không?

*Đáp án nháp của mô hình:* Không được góp vốn nếu không phải là trường hợp ngoại lệ, cụ thể là khi thực hiện phương án chuyển giao bắt buộc đã được phê duyệt.


**Gold: 32/2024/QH15 Điều 142 khoản 1 — QUY TẮC**

> 1. Công ty con, công ty liên kết của một tổ chức tín dụng không được góp vốn, mua cổ phần của tổ chức tín dụng đó.

**Gold: 32/2024/QH15 Điều 142 khoản 2 — NGOẠI LỆ**

> 2. Tổ chức tín dụng đang là công ty con, công ty liên kết của công ty kiểm soát không được góp vốn, mua cổ phần của công ty kiểm soát, công ty con, công ty liên kết khác của công ty kiểm soát đó, trừ trường hợp thực hiện phương án chuyển giao bắt buộc đã được phê duyệt.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Tổ chức tín dụng đang là công ty con, công ty liên kết của công ty kiểm soát không được góp vốn, mua cổ phần của công ty kiểm soát, công ty con, công ty liên kết khác của công ty kiểm soát đó, trừ trường hợp thực hiện phương án chuyển giao bắt buộc đã được phê duyệt.

---
## q575 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Nếu một quỹ tín dụng nhân dân được kiểm soát đặc biệt cần được phá sản, thì việc phê duyệt phương án phá sản và quyết định hạn mức chi trả bảo hiểm tiền gửi cho người gửi tiền sẽ được thực hiện như thế nào?

*Đáp án nháp của mô hình:* Phương án phá sản sẽ được hoàn thiện và trình Ngân hàng Nhà nước phê duyệt, sau đó Ngân hàng Nhà nước sẽ trình Chính phủ phê duyệt. Trong trường hợp này, nếu có ngoại lệ theo quy định, thì Ngân hàng Nhà nước sẽ trình Thủ tướng Chính phủ quyết định hạn mức chi trả bảo hiểm tiền gửi, với mức tối đa bằng số tiền gửi của cá nhân tại tổ chức tín dụng.


**Gold: 32/2024/QH15 Điều 188 khoản 3 — QUY TẮC**

> Sau khi Thủ tướng Chính phủ quyết định hạn mức bảo hiểm tiền gửi, Bankiểm soát đặc biệt có trách nhiệm phối hợp với quỹ tín dụng nhân dân được kiểmsoát đặc biệt, tổ chức bảo hiểm tiền gửi và ngân hàng hợp tác xã hoàn thiện phươngán phá sản quỹ tín dụng nhân dân được kiểm soát đặc biệt, trình Ngân hàng Nhànước phê duyệt.

**Gold: 32/2024/QH15 Điều 188 khoản 2 — NGOẠI LỆ**

> Sau khi phương án phá sản được phê duyệt, Ngân hàng Nhà nước trình Chính phủ phê duyệt, trừ trường hợp quy định tại khoản 3 Điều này.
> Sau khi phương án phá sản được phê duyệt, Ngân hàng Nhà nước trình Thủtướng Chính phủ quyết định hạn mức chi trả bảo hiểm tiền gửi cho người gửi tiền,tối đa bằng số tiền gửi của cá nhân được bảo hiểm tại tổ chức tín dụng.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Sau khi phương án phá sản được phê duyệt, Ngân hàng Nhà nước trình Chính phủ phê duyệt, trừ trường hợp quy định tại khoản 3 Điều này.
Sau khi phương án phá sản được phê duyệt, Ngân hàng Nhà nước trình Thủtướng Chính phủ quyết định hạn mức chi trả bảo hiểm tiền gửi cho người gửi tiền,tối đa bằng số tiền gửi của cá nhân được bảo hiểm tại tổ chức tín dụng.

---
## q576 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Bản sao di vật, cổ vật, bảo vật quốc gia phải đáp ứng yêu cầu gì để phân biệt với bản gốc, và chỉ được làm bản sao trong những trường hợp nào?

*Đáp án nháp của mô hình:* Có thể làm bản sao nếu di vật dễ bị hư hại và cần hạn chế sử dụng, nhưng bản sao không thay thế bản gốc, không được dùng vì mục đích lợi nhuận, và phải có chú thích rõ là bản sao để phân biệt với bản gốc.


**Gold: 45/2024/QH15 Điều 52 khoản 1 — QUY TẮC**

> 1. Bản sao di vật, cổ vật, bảo vật quốc gia là sản phẩm được làm từ bản gốc, giống như bản gốc về hình dáng, kích thước, chất liệu, màu sắc, trang trí, những đặc điểm khác, có dấu hiệu riêng và thể hiện rõ thời gian làm bản sao để phân biệt với bản gốc.

**Gold: 45/2024/QH15 Điều 52 khoản 2 — NGOẠI LỆ**

> 2. Việc làm bản sao di vật, cổ vật, bảo vật quốc gia chỉ được thực hiện nhằm mục đích bảo vệ và phát huy giá trị trong trường hợp di vật, cổ vật, bảo vật quốc gia dễ bị hư hại, cần hạn chế sử dụng. Bản sao di vật, cổ vật, bảo vật quốc gia không có giá trị tương đương bản gốc, không thay thế được bản gốc; không được sử dụng vì mục đích lợi nhuận; khi sử dụng phải có chú thích là bản sao.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* không được sử dụng vì mục đích lợi nhuận;

---
## q577 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi thực hiện nghiệm thu dự án hỗ trợ từ Quỹ hỗ trợ xây dựng chính sách, pháp luật, nếu dự án không áp dụng phương thức khoán chi thì cần phải làm gì để đảm bảo thủ tục được thực hiện đúng quy định?

*Đáp án nháp của mô hình:* Phải thực hiện nghiệm thu theo hợp đồng đã ký kết và đúng quy định tại Thông tư, đồng thời bảng tổng hợp phải nêu rõ dự toán được phê duyệt, chi phí thực tế kèm theo hóa đơn và chứng từ hợp pháp, hợp lệ.


**Gold: 10/2026/TT-BTP Điều 16 khoản 1 — QUY TẮC**

> Việc nghiệm thu được thực hiện theo hợp đồng hỗ trợ, tài trợ đã ký kết, quy định tại Thông tư này và phù hợp với quy định tại Điều 21 của Nghị định số 289/2025/NĐ-CP.

**Gold: 10/2026/TT-BTP Điều 16 khoản 2 điểm e — NGOẠI LỆ**

> Đối với các nội dung không áp dụng phương thức khoán chi theo quy định tại Thông tư này, bảng tổng hợp phải thể hiện rõ dự toán được phê duyệt, chi phí thực tế kèm theo hóa đơn, chứng từ hợp pháp, hợp lệ.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Đối với các nội dung không áp dụng phương thức khoán chi theo quy định tại Thông tư này, bảng tổng hợp phải thể hiện rõ dự toán được phê duyệt, chi phí thực tế kèm theo hóa đơn, chứng từ hợp pháp, hợp lệ.

---
## q578 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Tàu nước ngoài vào hoạt động tại vùng biển Việt Nam không thuộc vùng nước cảng biển có được phép đến và rời cảng mà không phải thực hiện thủ tục tàu thuyền đến, rời cảng biển không?

*Đáp án nháp của mô hình:* Không, tàu thuyền nước ngoài vào hoạt động tại vùng biển Việt Nam không thuộc vùng nước cảng biển vẫn phải thực hiện thủ tục đến, rời cảng biển tại Cảng vụ hàng hải quản lý khu vực đó, và cảng vụ phải giám sát hoạt động của tàu để đảm bảo an toàn hàng hải, an ninh hàng hải và phòng ngừa ô nhiễm môi trường.

**Cờ tự động:** trùng từ cao (89%)

**Gold: 95/2015/QH13 Điều 94 khoản 1 — QUY TẮC**

> 1. Tất cả các loại tàu thuyền không phân biệt quốc tịch, trọng tải và mục đích sử dụng chỉ được phép đến cảng biển khi có đủ điều kiện an toàn hàng hải, an ninh hàng hải, lao động hàng hải, bảo vệ môi trường và các điều kiện khác theo quy định của pháp luật.

**Gold: 95/2015/QH13 Điều 94 khoản 3 — NGOẠI LỆ**

> 3. Trường hợp tàu thuyền nước ngoài vào hoạt động tại vùng biển Việt Nam không thuộc vùng nước cảng biển, phải tiến hành thủ tục tàu thuyền đến, rời cảng biển tại Cảng vụ hàng hải quản lý khu vực đó. Cảng vụ hàng hải có trách nhiệm giám sát hoạt động của tàu thuyền bảo đảm an toàn hàng hải, an ninh hàng hải và phòng ngừa ô nhiễm môi trường.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trường hợp tàu thuyền nước ngoài vào hoạt động tại vùng biển Việt Nam không thuộc vùng nước cảng biển, phải tiến hành thủ tục tàu thuyền đến, rời cảng biển tại Cảng vụ hàng hải quản lý khu vực đó.

---
## q579 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi tiến hành khám xét, có được yêu cầu người bị khám xét đưa ra tài liệu liên quan đến vụ án không, nếu người đó từ chối hoặc không đưa đầy đủ tài liệu?

*Đáp án nháp của mô hình:* Có được yêu cầu người bị khám xét đưa ra tài liệu liên quan đến vụ án, nếu họ từ chối hoặc không đưa đầy đủ thì sẽ tiến hành khám xét, nhưng việc này không được xâm phạm đến tính mạng, sức khỏe, tài sản, danh dự và nhân phẩm của người bị khám xét.


**Gold: 101/2015/QH13 Điều 194 khoản 1 — QUY TẮC**

> Người tiến hành khám xét phải yêu cầu người bị khám xét đưa ra các tài liệu, đồ vật có liên quan đến vụ án, nếu họ từ chối hoặc đưa ra không đầy đủ các tài liệu, đồ vật liên quan đến vụ án thì tiến hành khám xét.

**Gold: 101/2015/QH13 Điều 194 khoản 2 — NGOẠI LỆ**

> Việc khám xét không được xâm phạm đến tính mạng, sức khỏe, tài sản, danh dự, nhân phẩm của người bị khám xét.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Việc khám xét không được xâm phạm đến tính mạng, sức khỏe, tài sản, danh dự, nhân phẩm của người bị khám xét.

---
## q580 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Theo pháp luật dân sự, quyền yêu cầu thực hiện nghĩa vụ có được chuyển giao cho người khác không, trường hợp nào không được chuyển giao, và có cần bên có nghĩa vụ đồng ý không?

*Đáp án nháp của mô hình:* Không, người lao động không thể chuyển giao quyền yêu cầu bồi thường thiệt hại do xâm phạm quyền lợi nghề nghiệp vì đây thuộc trường hợp ngoại lệ được pháp luật quy định không được chuyển giao quyền yêu cầu.


**Gold: 33/2005/QH11 Điều 309 khoản 1 — QUY TẮC**

> 1. Bên có quyền yêu cầu thực hiện nghĩa vụ dân sự có thể chuyển giao quyền yêu cầu đó cho người thế quyền theo thoả thuận, trừ những trường hợp sau đây:
> a) Quyền yêu cầu cấp dưỡng, yêu cầu bồi thường thiệt hại do xâm phạm đến tính mạng, sức khoẻ, danh dự, nhân phẩm, uy tín;
> b) Bên có quyền và bên có nghĩa vụ có thoả thuận không được chuyển giao quyền yêu cầu;
> c) Các trường hợp khác do pháp luật quy định.

**Gold: 33/2005/QH11 Điều 309 khoản 2 — NGOẠI LỆ**

> 2. Khi bên có quyền yêu cầu chuyển giao quyền yêu cầu cho người thế quyền thì người thế quyền trở thành bên có quyền yêu cầu.
> Người chuyển giao quyền yêu cầu phải báo cho bên có nghĩa vụ biết bằng văn bản về việc chuyển giao quyền yêu cầu. Việc chuyển giao quyền yêu cầu không cần có sự đồng ý của bên có nghĩa vụ, trừ trường hợp có thoả thuận khác hoặc pháp luật có quy định khác.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Việc chuyển giao quyền yêu cầu không cần có sự đồng ý của bên có nghĩa vụ, trừ trường hợp có thoả thuận khác hoặc pháp luật có quy định khác.

---
## q581 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Một nhà đầu tư chứng khoán chuyên nghiệp đã mua trái phiếu doanh nghiệp riêng lẻ trước khi được xác nhận tư cách, sau đó chuyển nhượng trái phiếu đó cho một người khác, thì có cần xác định lại tư cách nhà đầu tư chứng khoán chuyên nghiệp không?

*Đáp án nháp của mô hình:* Không cần xác định lại tư cách nhà đầu tư chứng khoán chuyên nghiệp nếu người này đã mua trái phiếu doanh nghiệp riêng lẻ trước khi được xác nhận, vì theo quy định ngoại lệ, việc xác định tư cách này có giá trị trong vòng 1 năm kể từ ngày được xác nhận và không cần làm lại khi chuyển nhượng trái phiếu đã mua.


**Gold: 200/2026/NĐ-CP Điều 9 khoản 1 điểm đ — QUY TẮC**

> Tài sản bảo đảm hoặc bảo lãnh thanh toán phải bảo đảm thanh toán toàn bộ gốc của trái phiếu. Tài sản bảo đảm không bao gồm cổ phần, cổ phiếu, trái phiếu, phần vốn góp của chính doanh nghiệp phát hành;

**Gold: 200/2026/NĐ-CP Điều 9 khoản 2 điểm b — NGOẠI LỆ**

> Việc xác định nhà đầu tư chứng khoán chuyên nghiệp tại điểm này có giá trị trong vòng 01 năm kể từ ngày được xác nhận;
> c) Nhà đầu tư chứng khoán chuyên nghiệp đã mua trái phiếu doanh nghiệp riêng lẻ khi giao dịch, chuyển nhượng trái phiếu đã mua không phải xác định lại tư cách nhà đầu tư chứng khoán chuyên nghiệp.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Việc xác định nhà đầu tư chứng khoán chuyên nghiệp tại điểm này có giá trị trong vòng 01 năm kể từ ngày được xác nhận;
c) Nhà đầu tư chứng khoán chuyên nghiệp đã mua trái phiếu doanh nghiệp riêng lẻ khi giao dịch, chuyển nhượng trái phiếu đã mua không phải xác định lại tư cách nhà đầu tư chứng khoán chuyên nghiệp.

---
## q582 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Khi xét xử phúc thẩm, nếu bị cáo đang bị tạm giam và còn thời hạn tạm giam theo quyết định sơ thẩm, thì có được tiếp tục tạm giam không, và nếu đã hết thời hạn tạm giam theo quyết định sơ thẩm thì có được tạm giam lại không?

*Đáp án nháp của mô hình:* Trong trường hợp còn thời hạn tạm giam theo quyết định sơ thẩm, Tòa án cấp phúc thẩm có thể sử dụng thời hạn đó để tiếp tục tạm giam. Nếu đã hết thời hạn tạm giam theo quyết định sơ thẩm, thì Chánh án hoặc Phó Chánh án sẽ ra quyết định tạm giam mới.

**Cờ tự động:** trùng từ cao (86%)

**Gold: 101/2015/QH13 Điều 347 khoản 1 — QUY TẮC**

> 1. Sau khi thụ lý vụ án, Tòa án cấp phúc thẩm có quyền quyết định việc áp dụng, thay đổi, hủy bỏ biện pháp ngăn chặn, biện pháp cưỡng chế. Việc áp dụng, thay đổi, hủy bỏ biện pháp tạm giam do Chánh án, Phó Chánh án Tòa án quyết định. Việc áp dụng, thay đổi, hủy bỏ các biện pháp ngăn chặn khác, biện pháp cưỡng chế do Thẩm phán chủ tọa phiên tòa quyết định.

**Gold: 101/2015/QH13 Điều 347 khoản 2 — NGOẠI LỆ**

> 2. Thời hạn tạm giam để chuẩn bị xét xử không được quá thời hạn chuẩn bị xét xử phúc thẩm quy định tại Điều 346 của Bộ luật này. Trường hợp còn thời hạn tạm giam bị cáo mà xét thấy cần phải tiếp tục tạm giam bị cáo thì Tòa án cấp phúc thẩm sử dụng thời hạn tạm giam theo quyết định tạm giam của Tòa án cấp sơ thẩm. Trường hợp đã hết thời hạn tạm giam bị cáo theo quyết định tạm giam của Tòa án cấp sơ thẩm thì Chánh án, Phó Chánh án Tòa án ra quyết định tạm giam mới. Đối với bị cáo đang bị tạm giam, nếu xét thấy cần tiếp tục tạm giam để hoàn thành việc xét xử thì Hội đồng xét xử ra quyết định tạm giam cho đến khi kết thúc phiên tòa.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Thời hạn tạm giam để chuẩn bị xét xử không được quá thời hạn chuẩn bị xét xử phúc thẩm quy định tại Điều 346 của Bộ luật này.

---
## q583 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi tuyển dụng viên chức, hồ sơ tuyển dụng gồm những giấy tờ gì, và người gian lận khi kê khai Phiếu đăng ký dự tuyển sẽ bị xử lý thế nào?

*Đáp án nháp của mô hình:* Không, nếu người dự tuyển có hành vi gian lận khi kê khai thông tin hoặc sử dụng văn bằng, chứng chỉ không đúng quy định, thì sẽ không được tiếp nhận vào kỳ tuyển dụng tiếp theo.

**Cờ tự động:** trùng từ cao (91%)

**Gold: 259/2026/NĐ-CP Điều 20 khoản 1 — QUY TẮC**

> Hồ sơ tuyển dụng bao gồm:
> a) Bản sao văn bằng, chứng chỉ (không bao gồm chứng chỉ tin học, ngoại ngữ) theo yêu cầu tại Thông báo tuyển dụng;

**Gold: 259/2026/NĐ-CP Điều 20 khoản 3 — NGOẠI LỆ**

> Đối với trường hợp người đăng ký dự tuyển có hành vi gian lận trong việc kê khai Phiếu đăng ký dự tuyển hoặc sử dụng văn bằng, chứng chỉ, chứng nhận không đúng quy định để tham gia dự tuyển thì không được tiếp nhận Phiếu đăng ký dự tuyển trong 01 kỳ tuyển dụng tiếp theo.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Đối với trường hợp người đăng ký dự tuyển có hành vi gian lận trong việc kê khai Phiếu đăng ký dự tuyển hoặc sử dụng văn bằng, chứng chỉ, chứng nhận không đúng quy định để tham gia dự tuyển thì không được tiếp nhận Phiếu đăng ký dự tuyển trong 01 kỳ tuyển dụng tiếp theo.

---
## q584 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Một người nước ngoài có được quyền thực hiện các hành vi dân sự tại Việt Nam như công dân Việt Nam không, nếu người đó có quốc tịch nước ngoài?

*Đáp án nháp của mô hình:* Có, người nước ngoài có thể có năng lực pháp luật dân sự tại Việt Nam như công dân Việt Nam, nhưng chỉ áp dụng trong trường hợp pháp luật Việt Nam không có quy định khác.


**Gold: 33/2005/QH11 Điều 761 khoản 1 — QUY TẮC**

> 1. Năng lực pháp luật dân sự của cá nhân là người nước ngoài được xác định theo pháp luật của nước mà người đó có quốc tịch.

**Gold: 33/2005/QH11 Điều 761 khoản 2 — NGOẠI LỆ**

> 2. Người nước ngoài có năng lực pháp luật dân sự tại Việt Nam như công dân Việt Nam, trừ trường hợp pháp luật Cộng hoà xã hội chủ nghĩa Việt Nam có quy định khác.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Người nước ngoài có năng lực pháp luật dân sự tại Việt Nam như công dân Việt Nam, trừ trường hợp pháp luật Cộng hoà xã hội chủ nghĩa Việt Nam có quy định khác.

---
## q585 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Doanh nghiệp muốn nhập khẩu máy móc, thiết bị đã qua sử dụng và muốn điều chỉnh danh mục nhập khẩu, thì cần làm gì? Nếu trong thời gian đó doanh nghiệp muốn lắp đặt và vận hành dây chuyền để giám định thì có được không?

*Đáp án nháp của mô hình:* Doanh nghiệp cần gửi văn bản đề nghị điều chỉnh danh mục cùng với xác nhận của tổ chức giám định được chỉ định đến cơ quan hải quan. Trong thời gian hàng hóa được bảo quản, doanh nghiệp chỉ được lắp đặt và vận hành dây chuyền để phục vụ giám định, không được dùng vào sản xuất.


**Gold: 56/2026/TT-BKHCN Điều 8 khoản 1 điểm c — QUY TẮC**

> Trường hợp danh mục máy móc, thiết bị thuộc dây chuyền công nghệ đã qua sử dụng dự kiến nhập khẩu có sự thay đổi, doanh nghiệp gửi văn bản đề nghị điều chỉnh danh mục máy móc, thiết bị nhập khẩu có xác nhận của tổ chức giám định được chỉ định về cơ quan hải quan nơi làm thủ tục nhập khẩu.

**Gold: 56/2026/TT-BKHCN Điều 8 khoản 2 điểm b — NGOẠI LỆ**

> Trong thời gian đưa hàng hóa về bảo quản theo quy định của pháp luật hải quan, doanh nghiệp chỉ được lắp đặt, vận hành dây chuyền công nghệ để phục vụ hoạt động giám định, không được đưa dây chuyền công nghệ vào sản xuất.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trong thời gian đưa hàng hóa về bảo quản theo quy định của pháp luật hải quan, doanh nghiệp chỉ được lắp đặt, vận hành dây chuyền công nghệ để phục vụ hoạt động giám định, không được đưa dây chuyền công nghệ vào sản xuất.

---
## q586 · xuyen_khoan · ngoai_le

Trạng thái: GIỮ
Câu hỏi: Người làm việc trong lực lượng chuyên trách bảo vệ an ninh mạng được hưởng những chế độ gì, và nếu họ không áp dụng lương theo hệ số thì mức hỗ trợ tăng thêm hằng tháng được xác định ra sao?

*Đáp án nháp của mô hình:* Người này có thể được hưởng tiền lương theo hệ số lương nếu thuộc trường hợp quy định tại quy tắc; tuy nhiên, nếu nhận hỗ trợ tăng thêm mỗi tháng thì không áp dụng chế độ tiền lương theo hệ số lương, mà mức hỗ trợ được xác định theo quy định về tiền lương và ngân sách nhà nước.


**Gold: 329/2026/NĐ-CP Điều 16 khoản 1 — QUY TẮC**

> 1. Người được tuyển chọn, tiếp nhận, bố trí, sử dụng, giao nhiệm vụ hoặc ký kết hợp đồng để thực hiện nhiệm vụ trong lực lượng chuyên trách bảo vệ an ninh mạng được hưởng tiền lương, tiền công, thù lao, phụ cấp, hỗ trợ và chế độ khác theo quy định của pháp luật, phù hợp với hình thức sử dụng, vị trí việc làm, chức danh, chức vụ, tính chất nhiệm vụ và kết quả thực hiện nhiệm vụ.

**Gold: 329/2026/NĐ-CP Điều 16 khoản 3 — NGOẠI LỆ**

> 3. Trường hợp người được hưởng hỗ trợ tăng thêm hằng tháng không áp dụng chế độ tiền lương theo hệ số lương hoặc pháp luật về tiền lương thay đổi căn cứ tính lương, mức hỗ trợ được xác định theo căn cứ tương ứng phù hợp với quy định của pháp luật về tiền lương, ngân sách nhà nước.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trường hợp người được hưởng hỗ trợ tăng thêm hằng tháng không áp dụng chế độ tiền lương theo hệ số lương hoặc pháp luật về tiền lương thay đổi căn cứ tính lương, mức hỗ trợ được xác định theo căn cứ tương ứng phù hợp với quy định của pháp luật về tiền lương, ngân sách nhà nước.

---
## q587 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi tổ hợp tác chấm dứt hoạt động thì phải báo cáo cho ai, và tài sản còn lại sau khi trả hết nợ được chia cho các tổ viên như thế nào?

*Đáp án nháp của mô hình:* Các thành viên có thể được chia tài sản của tổ theo tỷ lệ đóng góp nếu các khoản nợ đã được thanh toán xong và tài sản còn lại, trừ khi có thỏa thuận khác. Trong trường hợp này, tổ hợp tác phải báo cáo cho chính quyền địa phương để thực hiện thủ tục chấm dứt hợp đồng.


**Gold: 33/2005/QH11 Điều 120 khoản 1 điểm c — QUY TẮC**

> Trong trường hợp chấm dứt, tổ hợp tác phải báo cáo cho ủy ban nhân dân xã, phường, thị trấn đã chứng thực hợp đồng hợp tác.

**Gold: 33/2005/QH11 Điều 120 khoản 3 — NGOẠI LỆ**

> Trong trường hợp các khoản nợ đã được thanh toán xong mà tài sản của tổ vẫn còn thì được chia cho các tổ viên theo tỷ lệ tương ứng với phần đóng góp của mỗi người, trừ trường hợp có thoả thuận khác.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Trong trường hợp các khoản nợ đã được thanh toán xong mà tài sản của tổ vẫn còn thì được chia cho các tổ viên theo tỷ lệ tương ứng với phần đóng góp của mỗi người, trừ trường hợp có thoả thuận khác.

---
## q588 · xuyen_khoan · ngoai_le

Trạng thái: DỰ PHÒNG
Câu hỏi: Tại phiên tòa hình sự, bị cáo có những quyền gì khi tranh luận, và chủ tọa có được hạn chế thời gian hay cắt ý kiến của bị cáo không?

*Đáp án nháp của mô hình:* Có, bị cáo có quyền trình bày ý kiến, đưa ra chứng cứ và lập luận để đối đáp với Kiểm sát viên về các vấn đề liên quan đến vụ án, nhưng nếu những ý kiến đó bị cắt do không liên quan hoặc lặp lại, thì chủ toạ phiên tòa có quyền làm như vậy, và Kiểm sát viên phải đáp lại những ý kiến chưa được tranh luận.

**Cờ tự động:** trùng từ cao (85%)

**Gold: 101/2015/QH13 Điều 322 khoản 1 — QUY TẮC**

> 1. Bị cáo, người bào chữa, người tham gia tố tụng khác có quyền trình bày ý kiến, đưa ra chứng cứ, tài liệu và lập luận của mình để đối đáp với Kiểm sát viên về những chứng cứ xác định có tội, chứng cứ xác định vô tội; tính chất, mức độ nguy hiểm cho xã hội của hành vi phạm tội; hậu quả do hành vi phạm tội gây ra; nhân thân và vai trò của bị cáo trong vụ án; những tình tiết tăng nặng, giảm nhẹ trách nhiệm hình sự, mức hình phạt; trách nhiệm dân sự, xử lý vật chứng, biện pháp tư pháp; nguyên nhân, điều kiện phạm tội và những tình tiết khác có ý nghĩa đối với vụ án. Bị cáo, người bào chữa, người tham gia tố tụng khác có quyền đưa ra đề nghị của mình.

**Gold: 101/2015/QH13 Điều 322 khoản 3 — NGOẠI LỆ**

> 3. Chủ toạ phiên tòa không được hạn chế thời gian tranh luận, phải tạo điều kiện cho Kiểm sát viên, bị cáo, người bào chữa, bị hại, người tham gia tố tụng khác tranh luận, trình bày hết ý kiến nhưng có quyền cắt những ý kiến không liên quan đến vụ án và ý kiến lặp lại. Chủ tọa phiên tòa yêu cầu Kiểm sát viên phải đáp lại những ý kiến của người bào chữa, người tham gia tố tụng khác mà những ý kiến đó chưa được Kiểm sát viên tranh luận.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Chủ toạ phiên tòa không được hạn chế thời gian tranh luận, phải tạo điều kiện cho Kiểm sát viên, bị cáo, người bào chữa, bị hại, người tham gia tố tụng khác tranh luận, trình bày hết ý kiến nhưng có quyền cắt những ý kiến không liên quan đến vụ án và ý kiến lặp lại.

---
## q589 · xuyen_khoan · ngoai_le · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Ranh giới giữa các bất động sản liền kề có thể được xác định dựa vào đâu, và nếu rễ cây, cành cây vượt sang đất nhà bên thì phải xử lý thế nào?

*Đáp án nháp của mô hình:* Có được để nguyên nếu đã có thỏa thuận giữa các bên; nếu không có thỏa thuận, thì phải xén rễ và tỉa cành phần vượt quá, vì theo quy định, người sử dụng đất chỉ được trồng cây và làm việc trong khuôn viên theo ranh giới đã xác định.


**Gold: 33/2005/QH11 Điều 265 khoản 1 — QUY TẮC**

> Ranh giới cũng có thể được xác định theo tập quán hoặc theo ranh giới đã tồn tại từ ba mươi năm trở lên mà không có tranh chấp.

**Gold: 33/2005/QH11 Điều 265 khoản 2 — NGOẠI LỆ**

> Người sử dụng đất chỉ được trồng cây và làm các việc khác trong khuôn viên đất thuộc quyền sử dụng của mình và theo ranh giới đã được xác định; nếu rễ cây, cành cây vượt quá ranh giới thì phải xén rễ, tỉa cành phần vượt quá, trừ trường hợp có thoả thuận khác.

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Người sử dụng đất chỉ được trồng cây và làm các việc khác trong khuôn viên đất thuộc quyền sử dụng của mình và theo ranh giới đã được xác định; nếu rễ cây, cành cây vượt quá ranh giới thì phải xén rễ, tỉa cành phần vượt quá, trừ trường hợp có thoả thuận khác.

---
## q590 · xuyen_khoan · ngoai_le

Trạng thái: DỰ PHÒNG
Câu hỏi: Khi doanh nghiệp giải thể, nghị quyết giải thể phải có những nội dung chủ yếu nào và ai trực tiếp tổ chức thanh lý tài sản doanh nghiệp?

*Đáp án nháp của mô hình:* Có được, nếu doanh nghiệp tư nhân tổ chức thanh lý tài sản và thanh toán nợ bằng chính mình, nhưng chỉ được làm như vậy nếu điều lệ công ty không quy định thành lập tổ chức thanh lý riêng, trong khi việc giải thể phải được thông qua nghị quyết có các nội dung cụ thể như lý do, thời hạn thanh lý hợp đồng, phương án xử lý nghĩa vụ lao động và chữ ký của chủ doanh nghiệp.


**Gold: 59/2020/QH14 Điều 208 khoản 1 — QUY TẮC**

> 1. Thông qua nghị quyết, quyết định giải thể doanh nghiệp. Nghị quyết, quyết định giải thể doanh nghiệp phải bao gồm các nội dung chủ yếu sau đây:
> a) Tên, địa chỉ trụ sở chính của doanh nghiệp;
> b) Lý do giải thể;
> c) Thời hạn, thủ tục thanh lý hợp đồng và thanh toán các khoản nợ của doanh nghiệp;
> d) Phương án xử lý các nghĩa vụ phát sinh từ hợp đồng lao động;
> đ) Họ, tên, chữ ký của chủ doanh nghiệp tư nhân, chủ sở hữu công ty, Chủ tịch Hội đồng thành viên, Chủ tịch Hội đồng quản trị;

**Gold: 59/2020/QH14 Điều 208 khoản 2 — NGOẠI LỆ**

> 2. Chủ doanh nghiệp tư nhân, Hội đồng thành viên hoặc chủ sở hữu công ty, Hội đồng quản trị trực tiếp tổ chức thanh lý tài sản doanh nghiệp, trừ trường hợp Điều lệ công ty quy định thành lập tổ chức thanh lý riêng;

*Câu ngoại lệ (dùng chấm 'trả lời thiếu'):* Chủ doanh nghiệp tư nhân, Hội đồng thành viên hoặc chủ sở hữu công ty, Hội đồng quản trị trực tiếp tổ chức thanh lý tài sản doanh nghiệp, trừ trường hợp Điều lệ công ty quy định thành lập tổ chức thanh lý riêng;

---
## q591 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong tố tụng hình sự, khi xem xét dấu vết trên thân thể thì phải lập biên bản ra sao, và biên bản do Kiểm sát viên, Kiểm tra viên lập được thực hiện theo quy định nào?

*Đáp án nháp của mô hình:* Phải lập biên bản mô tả dấu vết và trong trường hợp cần thiết thì chụp ảnh, trưng cầu giám định.


**Gold: 101/2015/QH13 Điều 203 khoản 2 — NGUỒN**

> Khi xem xét dấu vết trên thân thể phải lập biên bản mô tả dấu vết để lại trên thân thể; trường hợp cần thiết phải chụp ảnh, trưng cầu giám định. Biên bản xem xét dấu vết trên thân thể được lập theo quy định tại Điều 178 của Bộ luật này.

**Gold: 101/2015/QH13 Điều 178 — ĐÍCH**

> Trường hợp Kiểm sát viên, Kiểm tra viên lập biên bản thì biên bản được thực hiện theo quy định tại Điều này.

---
## q592 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Người đại diện theo ủy quyền trong doanh nghiệp không đáp ứng tiêu chuẩn, điều kiện mới của Luật Doanh nghiệp thì có được tiếp tục làm nhiệm vụ không, và các tiêu chuẩn, điều kiện đó gồm những gì?

*Đáp án nháp của mô hình:* Vì người đó không đáp ứng đủ các tiêu chuẩn và điều kiện quy định trong Luật doanh nghiệp, cụ thể như không thuộc đối tượng được miễn trừ, không có quan hệ gia đình với người quản lý hoặc người có thẩm quyền bổ nhiệm, và không đáp ứng các điều kiện khác do Điều lệ công ty quy định.


**Gold: 59/2020/QH14 Điều 218 khoản 2 — NGUỒN**

> 2. Đối tượng là người quản lý doanh nghiệp, Kiểm soát viên và người đại diện theo ủy quyền mà không đáp ứng đủ tiêu chuẩn, điều kiện quy định tại điểm b khoản 5 Điều 14, khoản 3 Điều 64, khoản 3 Điều 93, khoản 3 Điều 101, các điểm a, b và c khoản 3 Điều 103, điểm d khoản 1 Điều 155, điểm b khoản 5 Điều 162 và khoản 2 Điều 169 của Luật này được tiếp tục thực hiện nhiệm vụ đến hết thời gian còn lại của nhiệm kỳ.
> Luật này được Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam khóa XIV, kỳ họp thứ 9 thông qua ngày 17 tháng 6 năm 2020.

**Gold: 59/2020/QH14 Điều 14 khoản 5 — ĐÍCH**

> 5. Người đại diện theo ủy quyền phải có các tiêu chuẩn và điều kiện sau đây:
> a) Không thuộc đối tượng quy định tại khoản 2 Điều 17 của Luật này;
> b) Thành viên, cổ đông là doanh nghiệp nhà nước theo quy định tại điểm b khoản 1 Điều 88 của Luật này không được cử người có quan hệ gia đình của người quản lý công ty và của người có thẩm quyền bổ nhiệm người quản lý công ty làm người đại diện tại công ty khác;
> c) Tiêu chuẩn và điều kiện khác do Điều lệ công ty quy định.

---
## q593 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Trong quy trình tuyển dụng viên chức, ai có trách nhiệm thảo luận và thống nhất về cơ cấu, số lượng, tiêu chuẩn và quy trình nhân sự?

*Đáp án nháp của mô hình:* Người đứng đầu và cấp phó của người đứng đầu đơn vị sử dụng viên chức


**Gold: 259/2026/NĐ-CP Điều 38 khoản 4 — NGUỒN**

> Thành phần: Thực hiện như quy định tại điểm d khoản 2 Điều 31 Nghị định này.

**Gold: 259/2026/NĐ-CP Điều 31 khoản 2 điểm a — ĐÍCH**

> Thành phần: Người đứng đầu, cấp phó của người đứng đầu đơn vị sử dụng viên chức.
> Hội nghị tập thể lãnh đạo thực hiện các nhiệm vụ sau đây:
> Thảo luận, rà soát, thống nhất về cơ cấu, số lượng, tiêu chuẩn, điều kiện và quy trình nhân sự.

---
## q594 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Khi mở một phòng giao dịch của ngân hàng nước ngoài tại khu thương mại tự do hay khu phi thuế quan, cần làm gì để công bố thông tin?

*Đáp án nháp của mô hình:* Phải thực hiện việc công bố thông tin theo quy định, và cụ thể hơn thì việc này được thực hiện theo hướng dẫn của Thống đốc Ngân hàng Nhà nước về mạng lưới hoạt động của ngân hàng thương mại và các quy định trong Thông tư này.


**Gold: 52/2026/TT-NHNN Điều 14 khoản 2 — NGUỒN**

> 2. Thực hiện việc công bố thông tin theo quy định tại khoản 3 Điều 4 Thông tư này.

**Gold: 52/2026/TT-NHNN Điều 4 khoản 3 — ĐÍCH**

> 3. Nguyên tắc lập, gửi và trả hồ sơ; việc thông báo thông tin cho cơ quan đăng ký kinh doanh; công bố thông tin của phòng giao dịch thực hiện theo quy định của Thống đốc Ngân hàng Nhà nước về mạng lưới hoạt động của ngân hàng thương mại đối với phòng giao dịch của ngân hàng thương mại và quy định tại Thông tư này.

---
## q595 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Ở công ty trách nhiệm hữu hạn một thành viên có Hội đồng thành viên, nếu Điều lệ không quy định khác thì Chủ tịch Hội đồng thành viên có được kiêm Giám đốc hoặc Tổng giám đốc không?

*Đáp án nháp của mô hình:* Theo quy định tại Luật doanh nghiệp, nhiệm kỳ, quyền và nghĩa vụ của Chủ tịch Hội đồng thành viên sẽ được áp dụng theo quy định tại Điều 56 và các quy định liên quan khác của Luật.


**Gold: 59/2020/QH14 Điều 80 khoản 3 — NGUỒN**

> Trường hợp Điều lệ công ty không có quy định khác, nhiệm kỳ, quyền và nghĩa vụ của Chủ tịch Hội đồng thành viên áp dụng theo quy định tại Điều 56 và quy định khác có liên quan của Luật này.

**Gold: 59/2020/QH14 Điều 56 khoản 1 — ĐÍCH**

> Chủ tịch Hội đồng thành viên có thể kiêm Giám đốc hoặc Tổng giám đốc công ty.

---
## q596 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Các chuyên gia, nhà khoa học trong nước và nước ngoài làm việc tại Việt Nam được hưởng những ưu đãi gì cụ thể?

*Đáp án nháp của mô hình:* Các chuyên gia, nhà khoa học được khuyến khích tham gia hoạt động khoa học, công nghệ và đổi mới sáng tạo tại Việt Nam; được hưởng ưu đãi về thu nhập, điều kiện làm việc, xuất cảnh, nhập cảnh, cư trú, nhà ở và các ưu đãi khác theo quy định của pháp luật, đồng thời được thực hiện các quyền như tham gia tư vấn, đề xuất ý kiến, hợp tác với tổ chức khác, tiếp cận thông tin và được khen thưởng theo quy định.


**Gold: 93/2025/QH15 Điều 55 khoản 7 — NGUỒN**

> 7. Chuyên gia, nhà khoa học trong nước, người Việt Nam định cư ở nước ngoài, chuyên gia, nhà khoa học nước ngoài được hưởng các ưu đãi sau đây:
> a) Được khuyến khích tham gia hoạt động khoa học, công nghệ và đổi mới sáng tạo tại Việt Nam;
> b) Chuyên gia, nhà khoa học là người Việt Nam định cư ở nước ngoài, chuyên gia, nhà khoa học nước ngoài trong thời gian làm việc tại Việt Nam có quyền, nghĩa vụ quy định tại Điều 51 và Điều 52 của Luật này và được hưởng ưu đãi về thu nhập, điều kiện làm việc, về xuất cảnh, nhập cảnh, cư trú, nhà ở và ưu đãi khác theo quy định của pháp luật.

**Gold: 93/2025/QH15 Điều 51 — ĐÍCH**

> Điều 51. Quyền của cá nhân hoạt động khoa học, công nghệ và đổi mới sáng tạo
> 1. Tự do sáng tạo, bình đẳng trong hoạt động khoa học, công nghệ và đổi mới sáng tạo.
> 2. Được cơ quan, tổ chức, đơn vị công tác giao nhiệm vụ, trang bị phương tiện và tạo điều kiện làm việc phù hợp.
> 3. Được tham gia tư vấn, đề xuất ý kiến về chính sách, pháp luật, Chiến lược phát triển khoa học, công nghệ và đổi mới sáng tạo, kế hoạch về khoa học, công nghệ và đổi mới sáng tạo.
> 4. Hợp tác với tổ chức, cá nhân khác để hoạt động khoa học, công nghệ và đổi mới sáng tạo, ký kết hợp đồng khoa học, công nghệ và đổi mới sáng tạo.
> 5. Được tiếp cận thông tin, cơ sở dữ liệu về khoa học, công nghệ và đổi mới sáng tạo để hoạt động khoa học, công nghệ và đổi mới sáng tạo.
> 6. Được tham gia tổ chức có hoạt động trong lĩnh vực khoa học, công nghệ và đổi mới sáng tạo; được tham gia hội, hiệp hội khoa học, công nghệ và đổi mới sáng tạo.
> 7. Được tham gia hoạt động đào tạo, tư vấn, hội nghị, hội thảo khoa học, công nghệ và đổi mới sáng tạo; tham gia hoạt động hợp tác quốc tế về khoa học, công nghệ và đổi mới sáng tạo.
> 8. Được xét công nhận, bổ nhiệm vào chức danh khoa học, chức danh công nghệ theo quy định của Luật này.
> 9. Được khen thưởng, hưởng quyền lợi, quyền ưu đãi, hỗ trợ theo quy định của Luật này và quy định khác của pháp luật có liên quan.

---
## q597 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi nộp hồ sơ khai thuế điện tử, cơ quan thuế sẽ chấp nhận hay từ chối hồ sơ trong bao lâu?

*Đáp án nháp của mô hình:* Cơ quan thuế sẽ gửi thông báo chấp nhận hoặc không chấp nhận hồ sơ khai thuế điện tử trong thời gian chậm nhất là một ngày làm việc kể từ ngày tiếp nhận đầy đủ hồ sơ.


**Gold: 19/2021/TT-BTC Điều 28 khoản 1 điểm a — NGUỒN**

> Cổng thông tin điện tử của Tổng cục Thuế gửi Thông báo chấp nhận/không chấp nhận hồ sơ khai thuế điện tử theo quy định tại Điều 16 Thông tư này và Thông báo chấp nhận/không chấp nhận hồ sơ hoàn thuế điện tử được thực hiện theo quy định tại điểm a.1 khoản này.

**Gold: 19/2021/TT-BTC Điều 16 khoản 2 điểm c — ĐÍCH**

> Chậm nhất 01 (một) ngày làm việc kể từ ngày tiếp nhận đầy đủ hồ sơ tài liệu kèm theo theo quy định, cơ quan thuế gửi Thông báo chấp nhận/không chấp nhận hồ sơ khai thuế điện tử (theo mẫu số 01-2/TB-TĐT ban hành kèm theo Thông tư này) theo quy định tại điểm b khoản này cho người nộp thuế theo quy định tại khoản 2 Điều 5 Thông tư này.

---
## q598 · dan_chieu · dan_chieu

Trạng thái: XOÁ
Câu hỏi: Khi thực hiện thẩm định báo cáo nghiên cứu khả thi cho một dự án đầu tư xây dựng, cơ quan nào có trách nhiệm tổ chức thẩm định nội dung liên quan đến phòng cháy và chữa cháy?

*Đáp án nháp của mô hình:* Cơ quan chuyên môn về xây dựng có trách nhiệm tổ chức thẩm định các nội dung liên quan đến phòng cháy và chữa cháy khi thực hiện thẩm định báo cáo nghiên cứu khả thi đầu tư xây dựng công trình.


**Gold: 135/2025/QH15 Điều 93 khoản 2 — NGUỒN**

> 2. Sửa đổi, bổ sung một số điểm của khoản 1 Điều 17 của Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 đã được sửa đổi, bổ sung một số điều theo Luật số 118/2025/QH15 như sau:
> a) Sửa đổi, bổ sung điểm b như sau:
> "b) Cơ quan chuyên môn về xây dựng tổ chức thẩm định các nội dung quy định tại các điểm a, b, c, d và đ khoản 1 Điều 16 của Luật này đối với dự án thuộc diện phải thẩm định thiết kế về phòng cháy và chữa cháy khi thực hiện thẩm định Báo cáo nghiên cứu khả thi đầu tư xây dựng công trình theo quy định của pháp luật về xây dựng;";
> b) Thay thế cụm từ "thiết kế xây dựng triển khai sau thiết kế cơ sở" bằng cụm từ "thiết kế xây dựng triển khai sau khi dự án được phê duyệt" tại điểm d và điểm đ.

**Gold: 135/2025/QH15 Điều 16 khoản 1 — ĐÍCH**

> 1. Trình tự đầu tư xây dựng dự án bao gồm các giai đoạn: chuẩn bị dự án, thực hiện dự án và kết thúc xây dựng.

---
## q599 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Khi tạm giam một người, cần phải có sự phê chuẩn của ai trước khi thực hiện?

*Đáp án nháp của mô hình:* Cần phải có sự phê chuẩn của Viện kiểm sát cùng cấp trước khi thực hiện việc tạm giam.


**Gold: 101/2015/QH13 Điều 119 khoản 5 — NGUỒN**

> Lệnh tạm giam của những người được quy định tại điểm a khoản 1 Điều 113 của Bộ luật này phải được Viện kiểm sát cùng cấp phê chuẩn trước khi thi hành. Trong thời hạn 03 ngày kể từ ngày nhận được lệnh tạm giam, đề nghị xét phê chuẩn và hồ sơ liên quan đến việc tạm giam, Viện kiểm sát phải ra quyết định phê chuẩn hoặc quyết định không phê chuẩn.

**Gold: 101/2015/QH13 Điều 113 khoản 1 điểm a — ĐÍCH**

> Trường hợp này, lệnh bắt phải được Viện kiểm sát cùng cấp phê chuẩn trước khi thi hành;

---
## q600 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Khi một ngân hàng thương mại muốn góp vốn vào một doanh nghiệp hoạt động trong lĩnh vực như bảo hiểm, chứng khoán hay tín dụng tiêu dùng, thì giới hạn về tỷ lệ góp vốn là bao nhiêu?

*Đáp án nháp của mô hình:* Mức góp vốn không được vượt quá 11% vốn điều lệ của doanh nghiệp nhận vốn góp.


**Gold: 32/2024/QH15 Điều 137 khoản 1 — NGUỒN**

> 1. Mức góp vốn, mua cổ phần của một ngân hàng thương mại và công ty con, công ty liên kết của ngân hàng thương mại đó vào một doanh nghiệp hoạt động trong lĩnh vực quy định tại khoản 4 Điều 111 của Luật này không được vượt quá 11% vốn điều lệ của doanh nghiệp nhận vốn góp.

**Gold: 32/2024/QH15 Điều 111 khoản 4 — ĐÍCH**

> 4. Ngân hàng thương mại được góp vốn, mua cổ phần của doanh nghiệp hoạt động trong các lĩnh vực sau đây:
> a) Bảo hiểm, chứng khoán, kiều hối, vàng, bao thanh toán, phát hành thẻ tín dụng, tín dụng tiêu dùng, dịch vụ trung gian thanh toán, thông tin tín dụng;
> b) Lĩnh vực khác không quy định tại điểm a khoản này sau khi được Ngân hàng Nhà nước chấp thuận bằng văn bản.

---
## q601 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi cổng thông tin điện tử của tổ chức cung cấp dịch vụ T-VAN bị lỗi, tổ chức này phải làm gì và người nộp thuế nộp hồ sơ thuế bằng giấy vào thời điểm nào thì được coi là đúng hạn?

*Đáp án nháp của mô hình:* Tổ chức cung cấp dịch vụ T-VAN phải thông báo ngay cho người nộp thuế và cơ quan thuế.


**Gold: 19/2021/TT-BTC Điều 46 khoản 1 điểm e — NGUỒN**

> Trường hợp có lỗi của Cổng thông tin điện tử của tổ chức cung cấp dịch vụ T-VAN thì tổ chức cung cấp dịch vụ T-VAN phải thực hiện thông báo ngay cho người nộp thuế, cơ quan thuế để thực hiện theo hướng dẫn tại Điều 9 Thông tư này.
> g) Thực hiện báo cáo về hoạt động cung cấp dịch vụ T-VAN với Tổng cục Thuế theo thỏa thuận đã ký với Tổng cục Thuế.

**Gold: 19/2021/TT-BTC Điều 9 khoản 3 điểm c — ĐÍCH**

> Hồ sơ thuế, chứng từ nộp NSNN bằng giấy nộp nêu trên nộp vào ngày làm việc tiếp theo liền kề ngày Cổng thông tin điện tử của Tổng cục Thuế bị lỗi là đúng hạn.

---
## q602 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Liên đoàn Luật sư Việt Nam có nhiệm vụ gì đối với luật sư công, và chương trình bồi dưỡng chuyên môn cho luật sư công có thời gian, nội dung như thế nào?

*Đáp án nháp của mô hình:* Liên đoàn Luật sư Việt Nam tham gia tổ chức kỳ kiểm tra kết quả tập sự hành nghề luật sư, tham gia xây dựng nội dung và chương trình bồi dưỡng cho luật sư công, cấp thẻ luật sư cho luật sư công và thực hiện các nhiệm vụ, quyền hạn khác theo quy định của pháp luật và Điều lệ.


**Gold: 364/2026/NĐ-CP Điều 27 khoản 1 — NGUỒN**

> 1. Liên đoàn Luật sư Việt Nam có các nhiệm vụ, quyền hạn sau đây:
> a) Tham gia tổ chức kỳ kiểm tra kết quả tập sự hành nghề luật sư;
> b) Tham gia xây dựng nội dung, chương trình bồi dưỡng cho luật sư công quy định tại Điều 18 của Nghị định này;
> c) Cấp Thẻ luật sư cho luật sư công;
> d) Các nhiệm vụ, quyền hạn khác theo quy định của pháp luật và Điều lệ Liên đoàn Luật sư Việt Nam.

**Gold: 364/2026/NĐ-CP Điều 18 — ĐÍCH**

> Điều 18. Bồi dưỡng chuyên môn, nghiệp vụ cho luật sư công
> 1. Sau khi được cấp Chứng chỉ hành nghề luật sư hoặc được tuyển dụng làm luật sư công đối với luật sư đã có Chứng chỉ hành nghề luật sư, luật sư công phải tham gia lớp bồi dưỡng chuyên môn, nghiệp vụ theo thông báo của Bộ Tư pháp.
> Thời gian bồi dưỡng tối thiểu là 10 ngày.
> Nội dung bồi dưỡng bao gồm: Pháp luật về luật sư và pháp luật về luật sư công; Quy tắc đạo đức và ứng xử nghề nghiệp luật sư Việt Nam; kỹ năng tham gia giải quyết công việc có tính chất pháp lý tại khu vực nhà nước và nội dung khác liên quan đến hoạt động của luật sư công.
> Trường hợp luật sư công không tham dự lớp bồi dưỡng thì cơ quan, doanh nghiệp quản lý luật sư công không phân công người đó thực hiện nhiệm vụ của luật sư công và yêu cầu tham gia lớp bồi dưỡng theo quy định.
> 2. Bộ Tư pháp có trách nhiệm xây dựng nội dung bồi dưỡng và tổ chức việc bồi dưỡng quy định tại khoản 1 Điều này.
> 3. Luật sư công có nghĩa vụ tham gia bồi dưỡng bắt buộc theo quy định của pháp luật về luật sư. Luật sư công đã tham gia bồi dưỡng chuyên môn, nghiệp vụ quy định tại khoản 1 Điều này thì được tính vào thời gian bồi dưỡng bắt buộc của năm đó.

---
## q603 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Khi doanh nghiệp được hỗ trợ bằng cách điều chuyển xe ô tô, giá trị còn lại của xe đó có thể vượt quá mức giá quy định không?

*Đáp án nháp của mô hình:* Không, giá trị còn lại của xe ô tô điều chuyển không được vượt quá mức giá quy định.


**Gold: 379/2026/NĐ-CP Điều 31 khoản 2 điểm b — NGUỒN**

> Trường hợp hỗ trợ bằng hiện vật thì thực hiện theo hình thức điều chuyển, giá trị còn lại của xe ô tô điều chuyển không vượt quá mức giá quy định tại điểm a khoản 5 Điều 3, khoản 1 Điều 21 Nghị định này. Việc hỗ trợ kinh phí để mua xe ô tô được thực hiện theo quy định của pháp luật về ngân sách nhà nước.

**Gold: 379/2026/NĐ-CP Điều 3 khoản 5 điểm a — ĐÍCH**

> Trường hợp xe ô tô được miễn các loại thuế (thuế nhập khẩu, thuế tiêu thụ đặc biệt, thuế giá trị gia tăng) thì phải tính đủ số thuế được miễn này vào mức giá xe để xác định tiêu chuẩn, định mức.

---
## q604 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Tổ chức tín dụng đã bị thu hồi Giấy phép hoặc không hoạt động ngân hàng 12 tháng liên tục trước khi luật các tổ chức tín dụng mới có hiệu lực thì sẽ bị giải thể hay phá sản?

*Đáp án nháp của mô hình:* Tổ chức tín dụng sẽ thực hiện phá sản theo quy định pháp luật hiện hành.


**Gold: 32/2024/QH15 Điều 210 khoản 10 — NGUỒN**

> 10. Đối với tổ chức tín dụng đã bị thu hồi Giấy phép hoặc không phát sinh hoạt động ngân hàng trong thời gian 12 tháng liên tục trước ngày Luật này có hiệu lực thi hành thực hiện như sau:
> a) Tổ chức tín dụng thuộc trường hợp giải thể theo quy định tại Điều 202 của Luật này thì thực hiện giải thể theo quy định của Luật này và quy định khác của pháp luật có liên quan;
> b) Tổ chức tín dụng không thuộc trường hợp giải thể theo quy định tại Điều 202 của Luật này thì thực hiện phá sản theo quy định tại Điều 203 của Luật này và quy định khác của pháp luật có liên quan.

**Gold: 32/2024/QH15 Điều 202 — ĐÍCH**

> Điều 202. Trường hợp giải thể, chấm dứt hoạt động tổ chức tín dụng, chi nhánh ngân hàng nước ngoài
> 1. Tổ chức tín dụng, chi nhánh ngân hàng nước ngoài không đề nghị gia hạn hoặc đề nghị gia hạn nhưng không được Ngân hàng Nhà nước chấp thuận bằng văn bản khi hết thời hạn hoạt động.
> 2. Tổ chức tín dụng, chi nhánh ngân hàng nước ngoài bị thu hồi Giấy phép.
> 3. Tổ chức tín dụng, chi nhánh ngân hàng nước ngoài tự nguyện giải thể nếu có khả năng thanh toán hết nợ và được Ngân hàng Nhà nước chấp thuận bằng văn bản.
> 4. Tổ chức tín dụng được can thiệp sớm hoặc được kiểm soát đặc biệt có tổ chức tín dụng tiếp nhận toàn bộ nghĩa vụ nợ.

---
## q605 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo luật tố tụng dân sự, phiên họp xét lại quyết định của Tòa án về đơn yêu cầu bị kháng cáo, kháng nghị được tiến hành ra sao, và khi nào vẫn được xét dù người phải thi hành vắng mặt?

*Đáp án nháp của mô hình:* Phiên họp để xét lại quyết định sẽ được tổ chức theo quy định tại Điều 355 của Bộ luật Tố tụng dân sự, cụ thể là khi có đơn yêu cầu từ người phải thi hành hoặc người đại diện hợp pháp của họ, và nếu họ vắng mặt sau hai lần được triệu tập hợp lệ thì vẫn được xét đơn.


**Gold: 24/2004/QH11 Điều 359 khoản 2 — NGUỒN**

> Phiên họp xét lại quyết định bị kháng cáo, kháng nghị được tiến hành như phiên họp xét đơn yêu cầu quy định tại Điều 355 của Bộ luật này.

**Gold: 24/2004/QH11 Điều 355 khoản 3 — ĐÍCH**

> Việc xét đơn yêu cầu vẫn được tiến hành nếu người phải thi hành hoặc người đại diện hợp pháp của họ có đơn yêu cầu Toà án xét đơn vắng mặt hoặc đã được triệu tập hợp lệ đến lần thứ hai mà vẫn vắng mặt.

---
## q606 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Khi xác định chi phí đầu tư xây dựng, chủ đầu tư được tham khảo những công cụ, nguồn thông tin nào, và hệ thống định mức xây dựng do những cơ quan nào ban hành?

*Đáp án nháp của mô hình:* Người ta có thể tham khảo hệ thống định mức xây dựng, chỉ số giá xây dựng, dữ liệu từ cơ sở dữ liệu quốc gia về hoạt động xây dựng, báo giá của nhà cung cấp trên thị trường, và dữ liệu chi phí công trình tương tự để xác định và quản lý chi phí đầu tư xây dựng.


**Gold: 206/2026/NĐ-CP Điều 29 khoản 4 — NGUỒN**

> 4. Chủ đầu tư được tham khảo, vận dụng, điều chỉnh hệ thống các công cụ về giá xây dựng, định mức xây dựng, giá các yếu tố chi phí trực tiếp cấu thành giá công tác xây dựng, chỉ số giá xây dựng quy định tại khoản 1 Điều 20, khoản 3 Điều 23, khoản 3 Điều 24 Nghị định này và các nguồn thông tin cơ sở dữ liệu trên Hệ thống thông tin, Cơ sở dữ liệu quốc gia về hoạt động xây dựng, báo giá của nhà cung cấp, sản xuất trên thị trường, dữ liệu chi phí công trình tương tự để xác định và quản lý chi phí đầu tư xây dựng.

**Gold: 206/2026/NĐ-CP Điều 20 khoản 1 — ĐÍCH**

> 1. Đối với hệ thống định mức xây dựng:
> a) Bộ Xây dựng tổ chức xây dựng, ban hành định mức xây dựng sử dụng chung trong phạm vi cả nước;
> b) Bộ quản lý công trình xây dựng chuyên ngành tổ chức xây dựng, ban hành định mức dự toán cho các công tác xây dựng thuộc chuyên ngành quản lý nhưng chưa có trong hệ thống định mức do Bộ Xây dựng ban hành;
> c) Ủy ban nhân dân cấp tỉnh tổ chức xây dựng, ban hành định mức dự toán cho các công tác xây dựng trên địa bàn địa phương nhưng chưa được Bộ Xây dựng, Bộ quản lý công trình xây dựng chuyên ngành ban hành.

---
## q607 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi xác định chi phí thiết bị trong dự án đầu tư xây dựng, giá mua thiết bị nhập khẩu được xác định dựa trên căn cứ nào?

*Đáp án nháp của mô hình:* Giá mua thiết bị được xác định theo quy định tại điểm đ khoản 5 Điều 6, cụ thể đối với thiết bị nhập khẩu cần tham khảo thông tin giá thị trường quốc tế.


**Gold: 206/2026/NĐ-CP Điều 12 khoản 3 điểm a — NGUỒN**

> Giá mua thiết bị được xác định theo quy định tại điểm đ khoản 5 Điều 6 Nghị định này.

**Gold: 206/2026/NĐ-CP Điều 6 khoản 5 điểm đ — ĐÍCH**

> Đối với thiết bị, vật tư nhập khẩu được tham khảo thông tin giá thị trường quốc tế (nếu có).

---
## q608 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Những đơn vị nào được thực hiện giám định di vật, cổ vật, và tổ chức kinh doanh dịch vụ giám định cổ vật phải đáp ứng điều kiện gì?

*Đáp án nháp của mô hình:* Cơ quan chuyên môn về văn hóa cấp tỉnh, bảo tàng công lập đáp ứng đủ điều kiện hoặc cơ sở kinh doanh giám định di vật, cổ vật được quy định tại đoạn này.

**Cờ tự động:** trùng từ cao (92%)

**Gold: 45/2024/QH15 Điều 41 khoản 3 — NGUỒN**

> 3. Cơ quan chuyên môn về văn hóa cấp tỉnh, bảo tàng công lập, đáp ứng đủ các điều kiện quy định tại khoản 2 Điều này hoặc cơ sở kinh doanh giám định di vật, cổ vật quy định tại khoản 1 Điều 79 của Luật này được thực hiện giám định di vật, cổ vật và chịu trách nhiệm trước pháp luật về kết quả giám định.

**Gold: 45/2024/QH15 Điều 79 khoản 1 — ĐÍCH**

> 1. Tổ chức, cá nhân được kinh doanh giám định di vật, cổ vật theo quy định của Luật này, quy định của pháp luật về đầu tư, doanh nghiệp và quy định khác của pháp luật có liên quan. Tổ chức kinh doanh giám định di vật, cổ vật còn phải đáp ứng đủ các điều kiện sau đây:
> a) Có trụ sở bảo đảm điều kiện để lưu giữ, bảo quản di vật, cổ vật được giám định;
> b) Có trang thiết bị, phương tiện thực hiện giám định;
> c) Có ít nhất 03 chuyên gia giám định di vật, cổ vật đủ tiêu chuẩn theo quy định tại khoản 4 Điều 41 của Luật này;
> d) Có giấy chứng nhận đủ điều kiện kinh doanh giám định di vật, cổ vật do cơ quan có thẩm quyền cấp.

---
## q609 · dan_chieu · dan_chieu · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Công ty trách nhiệm hữu hạn một thành viên trong lĩnh vực tín dụng phải điều chỉnh số lượng thành viên Hội đồng thành viên trước ngày nào để tuân thủ quy định?

*Đáp án nháp của mô hình:* Trước ngày 01 tháng 7 năm 2025


**Gold: 32/2024/QH15 Điều 210 khoản 8 — NGUỒN**

> Đến ngày Luật này có hiệu lực thi hành, Hội đồng thành viên của tổ chức tín dụng là công ty trách nhiệm hữu hạn một thành viên có số lượng thành viên Hội đồng thành viên vượt quá số lượng quy định tại điểm a khoản 1 Điều 73 của Luật này phải điều chỉnh để bảo đảm tuân thủ quy định tại điểm a khoản 1 Điều 73 của Luật này trước ngày 01 tháng 7 năm 2025.

**Gold: 32/2024/QH15 Điều 73 khoản 1 điểm b — ĐÍCH**

> Người đại diện theo ủy quyền phải có đủ các tiêu chuẩn, điều kiện quy định tại khoản 1 Điều 41 của Luật này;
> c) Bổ nhiệm với nhiệm kỳ không quá 05 năm, miễn nhiệm, bãi nhiệm Chủ tịch, thành viên khác của Hội đồng thành viên; Trưởng Ban, thành viên khác của Ban kiểm soát; Tổng giám đốc (Giám đốc), Phó Tổng giám đốc (Phó giám đốc), Kế toán trưởng;

---
## q610 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Khi người lao động làm việc tại một doanh nghiệp từ 12 tháng trở lên và bị mất việc do thay đổi cơ cấu hoặc lý do kinh tế, thì doanh nghiệp phải trả bao nhiêu trợ cấp mất việc làm?

*Đáp án nháp của mô hình:* Doanh nghiệp phải trả trợ cấp mất việc làm bằng 1 tháng tiền lương cho mỗi năm làm việc, nhưng ít nhất phải bằng 2 tháng tiền lương.


**Gold: 10/2012/QH13 Điều 49 khoản 1 — NGUỒN**

> 1. Người sử dụng lao động trả trợ cấp mất việc làm cho người lao động đã làm việc thường xuyên cho mình từ 12 tháng trở lên mà bị mất việc làm theo quy định tại Điều 44 và Điều 45 của Bộ luật này, mỗi năm làm việc trả 01 tháng tiền lương nhưng ít nhất phải bằng 02 tháng tiền lương.

**Gold: 10/2012/QH13 Điều 44 — ĐÍCH**

> Điều 44. Nghĩa vụ của người sử dụng lao động trong trường hợp thay đổi cơ cấu, công nghệ hoặc vì lý do kinh tế
> 1. Trường hợp thay đổi cơ cấu, công nghệ mà ảnh hưởng đến việc làm của nhiều người lao động, thì người sử dụng lao động có trách nhiệm xây dựng và thực hiện phương án sử dụng lao động theo quy định tại Điều 46 của Bộ luật này; trường hợp có chỗ làm việc mới thì ưu tiên đào tạo lại người lao động để tiếp tục sử dụng.
> Trong trường hợp người sử dụng lao động không thể giải quyết được việc làm mới mà phải cho người lao động thôi việc thì phải trả trợ cấp mất việc làm cho người lao động theo quy định tại Điều 49 của Bộ luật này.
> 2. Trong trường hợp vì lý do kinh tế mà nhiều người lao động có nguy cơ mất việc làm, phải thôi việc, thì người sử dụng lao động phải xây dựng và thực hiện phương án sử dụng lao động theo quy định tại Điều 46 của Bộ luật này.
> Trong trường hợp người sử dụng lao động không thể giải quyết được việc làm mà phải cho người lao động thôi việc thì phải trả trợ cấp mất việc làm cho người lao động theo quy định tại Điều 49 của Bộ luật này.
> 3. Việc cho thôi việc đối với nhiều người lao động theo quy định tại Điều này chỉ được tiến hành sau khi đã trao đổi với tổ chức đại diện tập thể lao động tại cơ sở và thông báo trước 30 ngày cho cơ quan quản lý nhà nước về lao động cấp tỉnh.

---
## q611 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Thư viện của cơ sở giáo dục nghề nghiệp có những chức năng, nhiệm vụ gì, kể cả nhiệm vụ chung của mọi thư viện lẫn nhiệm vụ riêng?

*Đáp án nháp của mô hình:* Phát triển tài nguyên thông tin phù hợp với nhu cầu học tập, nghiên cứu của người học, người dạy và cán bộ quản lý; tổ chức hoạt động khuyến đọc, hướng dẫn sử dụng thư viện và trang bị kỹ năng tìm kiếm, khai thác thông tin; thực hiện các nhiệm vụ khác được cơ sở giáo dục giao.


**Gold: 46/2019/QH14 Điều 15 khoản 4 — NGUỒN**

> 4. Thư viện cơ sở giáo dục nghề nghiệp và cơ sở giáo dục khác thực hiện chức năng, nhiệm vụ quy định tại Điều 4 của Luật này và các chức năng, nhiệm vụ sau đây:
> a) Phát triển tài nguyên thông tin phù hợp với nhu cầu học tập, nghiên cứu của người học, người dạy, cán bộ quản lý và mục tiêu, nội dung, chương trình đào tạo của cơ sở giáo dục;
> b) Tổ chức hoạt động khuyến đọc; hướng dẫn sử dụng thư viện, trang bị kỹ năng tìm kiếm, khai thác, sử dụng thông tin cho người học, người dạy và cán bộ quản lý;
> c) Thực hiện nhiệm vụ khác do cơ sở giáo dục giao.

**Gold: 46/2019/QH14 Điều 4 — ĐÍCH**

> Điều 4. Chức năng, nhiệm vụ của thư viện
> 1. Xây dựng, xử lý, lưu giữ, bảo quản, kết nối và phát triển tài nguyên thông tin phù hợp với người sử dụng thư viện.
> 2. Tổ chức sử dụng chung tài nguyên thông tin, sản phẩm thông tin và dịch vụ thư viện; truyền bá tri thức, giá trị văn hóa của dân tộc và nhân loại; phục vụ nhu cầu nghiên cứu, học tập, giải trí; góp phần hình thành và phát triển kiến thức, kỹ năng, phẩm chất, năng lực của người sử dụng thư viện.
> 3. Ứng dụng thành tựu khoa học và công nghệ, hiện đại hóa thư viện.
> 4. Phát triển văn hóa đọc và góp phần tạo môi trường học tập suốt đời cho Nhân dân, xây dựng xã hội học tập, nâng cao dân trí, xây dựng con người Việt Nam toàn diện.

---
## q612 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Ai có thẩm quyền quyết định cho thôi việc đối với công chức, và cơ quan sử dụng công chức phải đáp ứng điều kiện gì thì người đứng đầu mới được quyết định việc này?

*Đáp án nháp của mô hình:* Người đứng đầu cơ quan quản lý công chức hoặc cơ quan sử dụng công chức có thể được phân cấp thẩm quyền hoặc ủy quyền để quyết định thôi việc đối với công chức.


**Gold: 170/2025/NĐ-CP Điều 57 khoản 1 — NGUỒN**

> 1. Người đứng đầu cơ quan quản lý công chức hoặc cơ quan sử dụng công chức được phân cấp thẩm quyền tuyển dụng theo quy định tại Điều 7 Nghị định này quyết định cho thôi việc hoặc ủy quyền quyết định cho thôi việc đối với công chức.

**Gold: 170/2025/NĐ-CP Điều 7 — ĐÍCH**

> Điều 7. Cơ quan có thẩm quyền tuyển dụng công chức
> 1. Cơ quan quản lý công chức.
> 2. Cơ quan sử dụng công chức được giao biên chế, kinh phí hoạt động, có con dấu và tài khoản riêng, được phân cấp thẩm quyền hoặc ủy quyền tuyển dụng công chức.

---
## q613 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Cơ sở hóa chất dân sự tồn trữ những loại hóa chất nào thì phải tổ chức diễn tập ứng phó sự cố hóa chất định kỳ hằng năm?

*Đáp án nháp của mô hình:* Phải tổ chức diễn tập ứng phó sự cố hóa chất định kỳ hằng năm, nhưng cần xây dựng kế hoạch phòng ngừa và ứng phó sự cố hóa chất theo quy định của Chính phủ, đặc biệt khi tồn trữ lượng hóa chất vượt ngưỡng quy định.


**Gold: 69/2025/QH15 Điều 39 khoản 3 — NGUỒN**

> 3. Cơ sở hóa chất trong lĩnh vực dân sự có hoạt động tồn trữ hóa chất thuộc danh mục quy định tại khoản 2 Điều 37 của Luật này có nghĩa vụ tổ chức diễn tập ứng phó sự cố hóa chất định kỳ hằng năm.

**Gold: 69/2025/QH15 Điều 37 khoản 2 — ĐÍCH**

> 2. Chính phủ ban hành Danh mục hóa chất phải xây dựng Kế hoạch phòng ngừa, ứng phó sự cố hóa chất; quy định ngưỡng khối lượng tồn trữ hóa chất lớn nhất tại một thời điểm phải xây dựng Kế hoạch phòng ngừa, ứng phó sự cố hóa chất; quy định chi tiết nội dung, trình tự, thủ tục, thẩm quyền, thời điểm thẩm định, phê duyệt Kế hoạch phòng ngừa, ứng phó sự cố hóa chất.

---
## q614 · dan_chieu · dan_chieu

Trạng thái: GIỮ
Câu hỏi: Khi một công ty chứng khoán được thuê để tư vấn hồ sơ chào bán trái phiếu cho doanh nghiệp, thì công ty đó phải làm những việc gì cụ thể?

*Đáp án nháp của mô hình:* Công ty chứng khoán phải ký hợp đồng với doanh nghiệp phát hành, nêu rõ quyền hạn và trách nhiệm của mỗi bên; thực hiện các nghĩa vụ theo quy định, không được cung cấp thông tin sai sự thật hoặc dễ gây hiểu lầm về tình hình tài chính và hoạt động của doanh nghiệp; và phải chịu trách nhiệm trước pháp luật trong phạm vi tư vấn liên quan đến hồ sơ.


**Gold: 200/2026/NĐ-CP Điều 11 khoản 5 — NGUỒN**

> 5. Tổ chức tư vấn hồ sơ chào bán trái phiếu là công ty chứng khoán được phép cung cấp dịch vụ tư vấn hồ sơ chào bán chứng khoán theo quy định của pháp luật và có trách nhiệm:
> a) Phải ký hợp đồng cung cấp dịch vụ với doanh nghiệp phát hành, trong đó nêu rõ quyền hạn, trách nhiệm của mỗi bên;
> b) Khi cung cấp dịch vụ, có trách nhiệm theo quy định tại khoản 3 Điều 8 Nghị định này;
> c) Không được tư vấn, hỗ trợ doanh nghiệp phát hành cung cấp thông tin sai sự thật hoặc dễ gây hiểu lầm về trái phiếu và tình hình tài chính, hoạt động của doanh nghiệp phát hành tại hồ sơ chào bán;
> d) Thực hiện chế độ báo cáo theo quy định tại Nghị định này.

**Gold: 200/2026/NĐ-CP Điều 8 khoản 3 — ĐÍCH**

> 3. Tổ chức tư vấn hồ sơ thực hiện theo hợp đồng cung cấp dịch vụ ký kết với doanh nghiệp phát hành và có trách nhiệm như sau:
> a) Trung thực, cẩn trọng và tuân thủ đầy đủ quy định của pháp luật trong hoạt động tư vấn hồ sơ;
> b) Có trách nhiệm rà soát, kiểm tra các thông tin trong hồ sơ, bảo đảm việc phân tích, đánh giá được thực hiện hợp lý và cẩn trọng trên cơ sở các thông tin, số liệu, tài liệu được cung cấp, phải chịu trách nhiệm trước pháp luật trong phạm vi tư vấn liên quan đến hồ sơ, tài liệu báo cáo.

---
## q615 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Công ty tôi muốn được hoàn thuế giá trị gia tăng, nhưng không biết cơ quan thuế sẽ xử lý hồ sơ như thế nào, có phải kiểm tra trước hay không?

*Đáp án nháp của mô hình:* Cơ quan thuế sẽ phân loại hồ sơ hoàn thuế và tiến hành kiểm tra trước hoặc hoàn thuế trước, tùy theo quy định của pháp luật về quản lý thuế.


**Gold: 48/2024/QH15 Điều 15 khoản 10 — ĐÍCH**

> Cơ quan thuế phân loại hồ sơ hoàn thuế giá trị gia tăng thuộc diện hoàn thuế trước hoặc kiểm tra trước hoàn thuế và giải quyết hồ sơ hoàn thuế giá trị gia tăng theo quy định của pháp luật về quản lý thuế.

---
## q616 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Khi bán xăng, dầu tại cửa hàng cho khách hàng, thời điểm lập hóa đơn là khi nào?

*Đáp án nháp của mô hình:* Là thời điểm kết thúc việc bán xăng, dầu theo từng lần bán.


**Gold: 254/2026/NĐ-CP Điều 9 khoản 4 — DẪN**

> 4. Thời điểm lập hóa đơn đối với một số trường hợp cụ thể như sau:

**Gold: 254/2026/NĐ-CP Điều 9 khoản 4 điểm h — ĐÍCH**

> h) Đối với trường hợp bán xăng, dầu tại các cửa hàng bán lẻ cho khách hàng, thời điểm lập hóa đơn là thời điểm kết thúc việc bán xăng, dầu theo từng lần bán;

---
## q617 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi doanh nghiệp muốn kết nối với hệ thống thuế qua dịch vụ T-VAN, cần làm gì để được chấp nhận và ký thỏa thuận với Tổng cục Thuế?

*Đáp án nháp của mô hình:* Doanh nghiệp phải trải qua quá trình kiểm tra thực tế việc đáp ứng tiêu chuẩn kỹ thuật kết nối, và nếu đạt yêu cầu thì Tổng cục Thuế sẽ ký văn bản thỏa thuận với tổ chức cung cấp dịch vụ T-VAN.


**Gold: 19/2021/TT-BTC Điều 41 khoản 3 — DẪN**

> 3. Trình tự kết nối giữa Cổng thông tin điện tử của Tổng cục Thuế và hệ thống trao đổi thông tin của tổ chức cung cấp dịch vụ T-VAN

**Gold: 19/2021/TT-BTC Điều 41 khoản 3 điểm c — ĐÍCH**

> Tổng cục Thuế thực hiện kiểm tra thực tế việc đáp ứng tiêu chuẩn kỹ thuật kết nối tại doanh nghiệp và ký Biên bản kiểm tra. Nếu Biên bản kiểm tra có kết quả là đáp ứng các tiêu chuẩn kết nối thì Tổng cục Thuế ký văn bản thỏa thuận với tổ chức đăng ký cung cấp dịch vụ T-VAN.

---
## q618 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Muốn thay đổi đại diện người sở hữu trái phiếu doanh nghiệp thì cần bao nhiêu phần trăm số trái phiếu đang lưu hành chấp thuận?

*Đáp án nháp của mô hình:* Việc thay đổi đại diện người sở hữu trái phiếu sẽ được thực hiện nếu có ít nhất 65% số trái phiếu cùng loại đang lưu hành đồng thuận, đồng thời phải được cấp có thẩm quyền của doanh nghiệp phát hành phê duyệt.


**Gold: 200/2026/NĐ-CP Điều 11 khoản 6 điểm e — ĐÍCH**

> e) Đại diện người sở hữu trái phiếu được thay đổi khi được số người sở hữu trái phiếu đại diện từ 65% tổng số trái phiếu cùng loại đang lưu hành trở lên chấp thuận. Trường hợp thay đổi các điều khoản khác tại hợp đồng đại diện người sở hữu trái phiếu, việc thay đổi phải đồng thời được cấp có thẩm quyền của doanh nghiệp phát hành quy định tại khoản 3 Điều 10 Nghị định này thông qua;

---
## q619 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo quy định về sở hữu trí tuệ, khi có nhiều đồng tác giả thì số tiền thù lao do chủ sở hữu chi trả được phân chia giữa họ như thế nào?

*Đáp án nháp của mô hình:* Các đồng tác giả có thể tự thỏa thuận việc phân chia số tiền thù lao do chủ sở hữu chi trả.


**Gold: 93/2025/QH15 Điều 71 khoản 7 điểm c — ĐÍCH**

> Các đồng tác giả tự thỏa thuận việc phân chia số tiền thù lao do chủ sở hữu chi trả.";
> d) Sửa đổi, bổ sung điểm b khoản 2 Điều 164 như sau:
> "b) Tổ chức, cá nhân đầu tư cho tác giả chọn tạo hoặc phát hiện và phát triển giống cây trồng dưới hình thức giao việc, thuê việc, trừ trường hợp các bên có thỏa thuận khác;";

---
## q620 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Người nộp thuế đã có tài khoản trên cổng thông tin của cơ quan nhà nước có thẩm quyền khác muốn giao dịch điện tử với cơ quan thuế thì đăng ký như thế nào?

*Đáp án nháp của mô hình:* Phải đăng ký giao dịch điện tử với cơ quan thuế thông qua cổng thông tin điện tử của cơ quan nhà nước có thẩm quyền đã được kết nối với cổng thông tin của Tổng cục Thuế.


**Gold: 19/2021/TT-BTC Điều 10 khoản 2 — DẪN**

> 2. Đăng ký giao dịch với cơ quan thuế bằng phương thức điện tử thông qua Cổng thông tin điện tử của cơ quan nhà nước có thẩm quyền đã kết nối với Cổng thông tin điện tử của Tổng cục Thuế:

**Gold: 19/2021/TT-BTC Điều 10 khoản 2 điểm b — ĐÍCH**

> b) Đăng ký giao dịch với cơ quan thuế bằng phương thức điện tử thông qua Cổng thông tin điện tử của cơ quan nhà nước có thẩm quyền khác (trừ trường hợp quy định tại điểm a khoản này):
> Người nộp thuế đã có tài khoản của cơ quan nhà nước có thẩm quyền (trừ trường hợp quy định tại điểm a khoản này) muốn thực hiện giao dịch điện tử trong lĩnh vực thuế thì thực hiện đăng ký theo quy định tại khoản 1 Điều này.

---
## q621 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi lập hóa đơn dịch vụ thu phí sử dụng đường bộ, nội dung hóa đơn phải thể hiện những thông tin gì về từng lượt xe qua trạm thu phí?

*Đáp án nháp của mô hình:* Hóa đơn phải liệt kê chi tiết từng lượt xe lưu thông qua các trạm thu phí, bao gồm thời gian xe qua trạm và giá phí sử dụng đường bộ của từng lượt xe.


**Gold: 254/2026/NĐ-CP Điều 9 khoản 4 — DẪN**

> 4. Thời điểm lập hóa đơn đối với một số trường hợp cụ thể như sau:

**Gold: 254/2026/NĐ-CP Điều 9 khoản 4 điểm n — ĐÍCH**

> Nội dung hóa đơn liệt kê chi tiết từng lượt xe lưu thông qua các trạm thu phí (bao gồm: thời gian xe qua trạm, giá phí sử dụng đường bộ của từng lượt xe);

---
## q622 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Ở cấp tỉnh, ai có quyền quy định cụ thể về quy trình và thành phần tham dự các bước trong việc bổ nhiệm cán bộ lãnh đạo, quản lý thuộc phạm vi phụ trách?

*Đáp án nháp của mô hình:* Chủ tịch Ủy ban nhân dân tỉnh quy định cụ thể về thẩm quyền, quy trình, thủ tục bổ nhiệm và thành phần tham dự các bước trong quy trình bổ nhiệm cán bộ lãnh đạo, quản lý thuộc phạm vi phụ trách.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 4 — ĐÍCH**

> 4. Căn cứ điều kiện cụ thể của cơ quan, tổ chức, Bộ trưởng, Thủ trưởng cơ quan ngang Bộ, người đứng đầu tổ chức do Chính phủ, Thủ tướng Chính phủ thành lập mà không phải là đơn vị sự nghiệp công lập, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc Trung ương quy định cụ thể về thẩm quyền, quy trình, thủ tục bổ nhiệm, trách nhiệm tổ chức cuộc họp các bước; quyết định cụ thể thành phần tham dự các bước trong quy trình bổ nhiệm các chức vụ, chức danh lãnh đạo, quản lý thuộc phạm vi phụ trách, bảo đảm phù hợp với nguyên tắc theo quy định của cấp có thẩm quyền, quy định tại Nghị định này và quy định khác có liên quan.

---
## q623 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi thực hiện nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo với hình thức khoán chi đến sản phẩm cuối cùng, thì kinh phí cho công lao động được xử lý như thế nào?

*Đáp án nháp của mô hình:* Kinh phí được nhập vào nguồn thu của tổ chức chủ trì để trả cho cá nhân trực tiếp tham gia, hỗ trợ nhiệm vụ và những nội dung thuê khoán chuyên môn khác, trừ chi cho cá nhân không thuộc tổ chức đó.


**Gold: 93/2025/QH15 Điều 63 khoản 5 — DẪN**

> 5. Nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo áp dụng khoán chi đến sản phẩm cuối cùng hoặc khoán chi từng phần theo nội dung nghiên cứu thực hiện như sau:

**Gold: 93/2025/QH15 Điều 63 khoản 5 điểm c — ĐÍCH**

> Kinh phí chi cho công lao động phải nhập vào nguồn thu của tổ chức chủ trì để trả cho cá nhân trực tiếp tham gia nhiệm vụ, hỗ trợ nhiệm vụ và những nội dung thuê khoán chuyên môn khác, trừ khoản chi cho cá nhân không thuộc tổ chức chủ trì.
> 6. Quyết toán ngân sách nhà nước cho khoa học, công nghệ và đổi mới sáng tạo thực hiện theo quy định của pháp luật về ngân sách nhà nước, pháp luật về đầu tư công.

---
## q624 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Khi đơn vị sự nghiệp cần bổ nhiệm nhân sự vào hai vị trí viên chức quản lý trở lên cùng lúc thì việc giới thiệu, lựa chọn nhân sự thực hiện thế nào?

*Đáp án nháp của mô hình:* Đơn vị sẽ thực hiện quy trình giới thiệu và lựa chọn nhân sự như quy định đối với các bước tuyển dụng viên chức quản lý.


**Gold: 259/2026/NĐ-CP Điều 31 khoản 3 — ĐÍCH**

> 3. Trường hợp thực hiện quy trình bổ nhiệm nhân sự vào 02 vị trí việc làm viên chức quản lý trở lên trong cùng đơn vị thì cũng thực hiện theo nguyên tắc giới thiệu, lựa chọn nhân sự như ở các bước quy định tại Điều này.

---
## q625 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Tổ chức giám định máy móc, thiết bị đã qua sử dụng nhập khẩu nộp hồ sơ đề nghị cấp lại quyết định chỉ định thì trong bao lâu được giải quyết?

*Đáp án nháp của mô hình:* Trong thời hạn 05 ngày làm việc kể từ khi nhận được hồ sơ đầy đủ, đúng quy định, cơ quan chỉ định sẽ xem xét và cấp lại quyết định chỉ định.


**Gold: 56/2026/TT-BKHCN Điều 12 khoản 4 — DẪN**

> 4. Trình tự thủ tục chỉ định

**Gold: 56/2026/TT-BKHCN Điều 12 khoản 4 điểm b — ĐÍCH**

> Trong thời hạn 05 ngày làm việc kể từ khi nhận được hồ sơ đầy đủ, đúng quy định, cơ quan chỉ định xem xét, cấp lại quyết định chỉ định. Trường hợp không đáp ứng yêu cầu, cơ quan chỉ định trả lời bằng văn bản và nêu rõ lý do.

---
## q626 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Người nộp thuế có thể khai thuế điện tử bằng cách sử dụng phần mềm nào và làm thế nào để gửi hồ sơ đến cơ quan thuế?

*Đáp án nháp của mô hình:* Người nộp thuế có thể sử dụng phần mềm hoặc công cụ hỗ trợ kê khai do cơ quan thuế cung cấp hoặc của người nộp thuế, miễn là đáp ứng chuẩn định dạng dữ liệu của cơ quan thuế, sau đó truy cập vào cổng thông tin điện tử đã lựa chọn, ký điện tử và gửi hồ sơ khai thuế điện tử đến cơ quan thuế.


**Gold: 19/2021/TT-BTC Điều 4 khoản 5 — DẪN**

> 5. Người nộp thuế lập và gửi hồ sơ thuế điện tử, chứng từ nộp NSNN điện tử theo một trong các phương thức sau:

**Gold: 19/2021/TT-BTC Điều 4 khoản 5 điểm b — ĐÍCH**

> b) Riêng hồ sơ khai thuế, người nộp thuế được lựa chọn thêm phương thức lập hồ sơ khai thuế bằng phần mềm, công cụ hỗ trợ kê khai do cơ quan thuế cung cấp hoặc của người nộp thuế đáp ứng chuẩn định dạng dữ liệu của cơ quan thuế; sau đó truy cập vào Cổng thông tin điện tử mà người nộp thuế lựa chọn, ký điện tử và gửi hồ sơ khai thuế điện tử đến cơ quan thuế.

---
## q627 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Luật Trật tự, an toàn giao thông đường bộ được Quốc hội thông qua vào thời điểm nào?

*Đáp án nháp của mô hình:* Vào ngày 27 tháng 6 năm 2024


**Gold: 36/2024/QH15 Điều 89 khoản 7 — ĐÍCH**

> Luật này được Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam khóa XV, kỳ họp thứ 7 thông qua ngày 27 tháng 6 năm 2024.

---
## q628 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Khi tổ chức giám định cần cấp lại quyết định chỉ định nhưng bị mất, thất lạc hoặc hư hỏng, cần nộp những tài liệu gì?

*Đáp án nháp của mô hình:* Tổ chức đó phải nộp đơn đề nghị cấp lại quyết định chỉ định theo mẫu quy định và bản sao giấy tờ pháp lý chứng minh việc thay đổi tên hoặc địa chỉ nếu có, hoặc bản sao giấy tờ pháp lý liên quan nếu do mất, thất lạc hoặc hư hỏng.


**Gold: 56/2026/TT-BKHCN Điều 12 khoản 3 — DẪN**

> 3. Hồ sơ đăng ký chỉ định

**Gold: 56/2026/TT-BKHCN Điều 12 khoản 3 điểm c — ĐÍCH**

> c) Trường hợp cấp lại đối với tổ chức giám định có Quyết định chỉ định còn hiệu lực nhưng bị mất, thất lạc, hư hỏng hoặc thay đổi tên, địa chỉ:
> c1) Trường hợp đề nghị cấp lại do thay đổi tên hoặc địa chỉ, tổ chức giám định nộp bổ sung tài liệu chứng minh việc thay đổi, bao gồm: Đơn đề nghị cấp lại quyết định chỉ định theo quy định tại Mẫu số 10 Phụ lục II ban hành kèm theo Thông tư này; bản sao giấy tờ pháp lý thể hiện việc thay đổi tên hoặc địa chỉ, gồm một trong các giấy tờ: Giấy chứng nhận đăng ký doanh nghiệp, Giấy chứng nhận đăng ký đầu tư, hoặc giấy tờ hợp lệ khác theo quy định của pháp luật;
> c2) Trường hợp đề nghị cấp lại do bị mất, thất lạc, hư hỏng, hồ sơ gồm: Đơn đề nghị cấp lại quyết định chỉ định theo quy định tại Mẫu số 10 Phụ lục II ban hành kèm theo Thông tư này.

---
## q629 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo luật về các tổ chức tín dụng, tổ chức tín dụng hỗ trợ được hiểu là gì?

*Đáp án nháp của mô hình:* Là các tổ chức tín dụng tham gia vào việc quản trị, điều hành, kiểm soát và hỗ trợ hoạt động, tài chính cho các tổ chức tín dụng đang được kiểm soát đặc biệt.


**Gold: 32/2024/QH15 Điều 4 — DẪN**

> Trong Luật này, các từ ngữ dưới đây được hiểu như sau:

**Gold: 32/2024/QH15 Điều 4 khoản 38 — ĐÍCH**

> Tổ chức tín dụng bao gồm ngân hàng, tổ chức tín dụng phi ngân hàng, tổ chức tài chính vi mô và quỹ tín dụng nhân dân.
> 39. Tổ chức tín dụng hỗ trợ là tổ chức tín dụng tham gia quản trị, điều hành, kiểm soát, hỗ trợ tổ chức, hoạt động và tài chính cho tổ chức tín dụng được kiểm soát đặc biệt.

---
## q630 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Trường dự bị đại học khi nào được giải thể?

*Đáp án nháp của mô hình:* Khi trường thuộc một trong các trường hợp giống như trường phổ thông có cấp học cao nhất là trung học phổ thông.


**Gold: 360/2026/NĐ-CP Điều 35 khoản 6 — DẪN**

> 6. Giải thể trường dự bị đại học:

**Gold: 360/2026/NĐ-CP Điều 35 khoản 6 điểm a — ĐÍCH**

> a) Trường dự bị đại học bị giải thể khi thuộc một trong các trường hợp như đối với trường phổ thông trong đó có cấp học cao nhất là trung học phổ thông quy định tại Điều 33 Nghị định này;

---
## q631 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Theo chế độ kế toán, đơn vị phải mở sổ kế toán vào lúc nào và số liệu sổ kế toán năm sau phải nối tiếp năm trước ra sao?

*Đáp án nháp của mô hình:* Sổ kế toán phải được mở vào đầu kỳ kế toán năm hoặc ngay sau khi có quyết định thành lập đơn vị, và thông tin số liệu phải liên tục từ khi mở sổ đến khi khóa sổ, kế tiếp thông tin của năm trước.


**Gold: 107/2026/TT-BTC Điều 10 khoản 4 — DẪN**

> 4. Trách nhiệm của người quản lý và ghi sổ kế toán

**Gold: 107/2026/TT-BTC Điều 10 khoản 4 điểm đ — ĐÍCH**

> Thông tin, số liệu ghi trên sổ kế toán của năm sau phải kế tiếp thông tin, số liệu ghi trên sổ kế toán của năm trước liền kề, đảm bảo liên tục từ khi mở sổ đến khi khoá sổ.
> 5. Mở sổ kế toán
> a) Sổ kế toán phải được mở vào đầu kỳ kế toán năm hoặc ngay sau khi có quyết định thành lập đơn vị.

---
## q632 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Hồ sơ, thủ tục xác định đối tượng không chịu thuế giá trị gia tăng do ai quy định?

*Đáp án nháp của mô hình:* Cần có hồ sơ và thủ tục do Bộ trưởng Bộ Tài chính quy định cụ thể.


**Gold: 48/2024/QH15 Điều 5 khoản 28 — ĐÍCH**

> 28. Chính phủ quy định chi tiết Điều này. Bộ trưởng Bộ Tài chính quy định hồ sơ, thủ tục xác định đối tượng không chịu thuế giá trị gia tăng quy định tại Điều này.

---
## q633 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Người nộp thuế muốn đăng ký nộp thuế điện tử, nhưng cần phải có sự chấp nhận từ ngân hàng hoặc tổ chức thanh toán, thì thời gian để ngân hàng đó xác nhận việc chấp nhận là bao lâu?

*Đáp án nháp của mô hình:* Không quá 3 ngày làm việc kể từ ngày nhận được bản đăng ký của người nộp thuế.


**Gold: 19/2021/TT-BTC Điều 10 khoản 5 — ĐÍCH**

> Ngân hàng hoặc tổ chức cung ứng dịch vụ trung gian thanh toán nơi người nộp thuế mở tài khoản gửi thông báo (theo mẫu số 04/TB-TĐT ban hành kèm theo Thông tư này) về việc chấp nhận hoặc không chấp nhận đăng ký nộp thuế điện tử cho người nộp thuế qua Cổng thông tin điện tử của Tổng cục Thuế trong thời hạn chậm nhất là 03 (ba) ngày làm việc kể từ ngày nhận được bản đăng ký của người nộp thuế.

---
## q634 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Luật Nhà ở được sửa đổi thế nào để bổ sung tổng công trình sư khoa học, công nghệ và nhân tài có đóng góp quan trọng cho quốc gia vào nhóm đối tượng hưởng chính sách nhà ở?

*Đáp án nháp của mô hình:* Cá nhân đó phải được cấp có thẩm quyền công nhận theo quy định của pháp luật có liên quan.


**Gold: 93/2025/QH15 Điều 71 khoản 8 — ĐÍCH**

> 8. Sửa đổi, bổ sung điểm e khoản 1 Điều 45 của Luật Nhà ở số 27/2023/QH15 đã được sửa đổi, bổ sung một số điều theo Luật số 43/2024/QH15, Luật số 47/2024/QH15, Luật số 84/2025/QH15 và Luật số 90/2025/QH15 như sau:
> "e) Tổng công trình sư theo quy định của pháp luật về khoa học, công nghệ và đổi mới sáng tạo; nhân tài có đóng góp quan trọng cho quốc gia được cấp có thẩm quyền công nhận theo quy định khác của pháp luật có liên quan;".

---
## q635 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong quy trình bổ nhiệm viên chức quản lý từ nguồn nhân sự tại chỗ, hội nghị tập thể lãnh đạo phải nghe báo cáo những nội dung gì?

*Đáp án nháp của mô hình:* Các bước gồm: nghe báo cáo về kết quả lấy phiếu đánh giá ở từng bước, nhận xét của cấp ủy đảng cùng cấp có thẩm quyền (nếu đơn vị không do đảng ủy lãnh đạo toàn diện), và xác minh, kết luận các vấn đề mới phát sinh liên quan đến nhân sự nếu có.


**Gold: 259/2026/NĐ-CP Điều 31 khoản 2 — DẪN**

> 2. Thực hiện quy trình bổ nhiệm đối với nguồn nhân sự tại chỗ

**Gold: 259/2026/NĐ-CP Điều 31 khoản 2 điểm d — ĐÍCH**

> Hội nghị tập thể lãnh đạo thực hiện các nhiệm vụ sau đây:
> Nghe cơ quan, bộ phận tham mưu về tổ chức cán bộ báo cáo về kết quả lấy phiếu ở các bước, ý kiến đánh giá, nhận xét của cấp ủy đảng cùng cấp có thẩm quyền (đối với những đơn vị nơi đảng ủy không lãnh đạo toàn diện); kết quả xác minh, kết luận những vấn đề mới nảy sinh đối với nhân sự (nếu có);

---
## q636 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Doanh nghiệp nào có thể được hoàn thuế giá trị gia tăng nếu có quyết định từ cơ quan có thẩm quyền?

*Đáp án nháp của mô hình:* Doanh nghiệp có cơ sở kinh doanh được cơ quan có thẩm quyền quyết định hoàn thuế giá trị gia tăng, hoặc trong trường hợp hoàn thuế theo điều ước quốc tế mà Việt Nam là thành viên.


**Gold: 48/2024/QH15 Điều 15 khoản 8 — ĐÍCH**

> 8. Cơ sở kinh doanh có quyết định hoàn thuế giá trị gia tăng của cơ quan có thẩm quyền theo quy định của pháp luật và trường hợp hoàn thuế giá trị gia tăng theo điều ước quốc tế mà nước Cộng hòa xã hội chủ nghĩa Việt Nam là thành viên.

---
## q637 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi một di tích được xếp hạng, người quản lý cần làm gì ngay lập tức để xác định ranh giới bảo vệ?

*Đáp án nháp của mô hình:* Phải cắm mốc giới khu vực bảo vệ di tích ngay sau khi di tích được xếp hạng, và phải căn cứ vào bản đồ và biên bản khoanh vùng đã có trong hồ sơ khoa học di tích.


**Gold: 45/2024/QH15 Điều 27 khoản 7 — ĐÍCH**

> Việc cắm mốc giới khu vực bảo vệ di tích phải được tiến hành ngay sau thời điểm di tích được xếp hạng theo quy định của Luật này, quy định khác của pháp luật có liên quan và phải bảo đảm nguyên tắc sau đây:
> a) Phân định rõ ranh giới khu vực bảo vệ di tích với khu vực tiếp giáp trên thực địa theo biên bản và bản đồ khoanh vùng khu vực bảo vệ di tích trong hồ sơ khoa học di tích đã xếp hạng;

---
## q638 · dieu_dai · dieu_dai

Trạng thái: XOÁ
Câu hỏi: Khi hợp đồng lao động được chấm dứt, người lao động có quyền được bồi thường thiệt hại hay trợ cấp nào không?

*Đáp án nháp của mô hình:* Có, người lao động có quyền được bồi thường thiệt hại hoặc nhận trợ cấp khi hợp đồng lao động được chấm dứt.


**Gold: 45/2019/QH14 Điều 219 khoản 4 điểm b — ĐÍCH**

> b) Về bồi thường thiệt hại, trợ cấp khi chấm dứt hợp đồng lao động;

---
## q639 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Hàng hóa công ty cho thuê tài chính nhập khẩu từ nước ngoài rồi chở thẳng vào khu phi thuế quan để cho doanh nghiệp trong khu thuê tài chính có phải chịu thuế giá trị gia tăng không?

*Đáp án nháp của mô hình:* Hàng hóa được nhập khẩu và vận chuyển thẳng vào khu phi thuế quan để cho doanh nghiệp trong khu đó thuê tài chính, không phải chịu thuế giá trị gia tăng trong quá trình này.


**Gold: 48/2024/QH15 Điều 5 khoản 20 — ĐÍCH**

> Hàng hóa nhập khẩu từ nước ngoài của công ty cho thuê tài chính được vận chuyển thẳng vào khu phi thuế quan để cho doanh nghiệp trong khu phi thuế quan thuê tài chính.
> 21. Chuyển giao công nghệ theo quy định của Luật Chuyển giao công nghệ; chuyển nhượng quyền sở hữu trí tuệ theo quy định của Luật Sở hữu trí tuệ; sản phẩm phần mềm và dịch vụ phần mềm theo quy định của pháp luật.

---
## q640 · dieu_dai · dieu_dai

Trạng thái: GIỮ
Câu hỏi: Khi cần điều chỉnh ranh giới khu vực bảo vệ I hoặc II của một di tích được xếp hạng ở phạm vi quốc gia, cần đảm bảo những điều kiện gì?

*Đáp án nháp của mô hình:* Việc điều chỉnh phải đảm bảo bảo tồn nguyên vẹn yếu tố gốc cấu thành di tích (với khu vực bảo vệ I) hoặc ngăn chặn các yếu tố ảnh hưởng tiêu cực đến yếu tố gốc và bảo vệ cảnh quan văn hóa (với khu vực bảo vệ II), đồng thời tuân thủ các nguyên tắc quy định trong pháp luật.


**Gold: 45/2024/QH15 Điều 27 khoản 9 — ĐÍCH**

> 9. Việc điều chỉnh thu hẹp hoặc mở rộng ranh giới khu vực bảo vệ I và khu vực bảo vệ II của di tích được xếp hạng ở phạm vi quốc gia được quy định như sau:
> a) Khu vực bảo vệ I của di tích chỉ được điều chỉnh khi phương án điều chỉnh bảo đảm bảo tồn nguyên vẹn yếu tố gốc cấu thành di tích, bảo đảm thực hiện theo nguyên tắc quy định tại khoản 2 Điều này;
> b) Khu vực bảo vệ II của di tích chỉ được điều chỉnh khi phương án điều chỉnh bảo đảm ngăn chặn được các yếu tố có thể tác động, làm ảnh hưởng tiêu cực đến yếu tố gốc cấu thành di tích, bảo vệ được cảnh quan văn hóa của di tích, bảo đảm thực hiện theo nguyên tắc quy định tại khoản 3 Điều này;
> c) Việc điều chỉnh khu vực bảo vệ di tích quy định tại điểm a và điểm b khoản này được thực hiện như quy định tại khoản 5 và khoản 6 Điều này.

---
## q641 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Sau khi giải thể trường dự bị đại học, đất và tài sản trên đất sẽ được xử lý như thế nào?

*Đáp án nháp của mô hình:* Đất đai và các tài sản trên đất sẽ được xử lý theo quy định của pháp luật có liên quan.


**Gold: 360/2026/NĐ-CP Điều 35 khoản 6 — DẪN**

> 6. Giải thể trường dự bị đại học:

**Gold: 360/2026/NĐ-CP Điều 35 khoản 6 điểm c — ĐÍCH**

> Sau khi quyết định giải thể trường dự bị đại học có hiệu lực, đất đai và các tài sản trên đất được xử lý theo quy định của pháp luật có liên quan.

---
## q642 · dieu_dai · dieu_dai

Trạng thái: DỰ PHÒNG
Câu hỏi: Người có giấy phép lái xe hạng FD được cấp trước khi luật trật tự, an toàn giao thông đường bộ có hiệu lực thì được đổi sang hạng giấy phép nào?

*Đáp án nháp của mô hình:* Người này phải đã có giấy phép lái xe hạng FD được cấp trước ngày Luật Trật tự, an toàn giao thông đường bộ có hiệu lực thi hành và có nhu cầu đổi sang giấy phép lái xe hạng D2E cùng với chứng chỉ điều khiển xe máy chuyên dùng.


**Gold: 36/2024/QH15 Điều 89 khoản 3 — DẪN**

> 3. Trường hợp người có giấy phép lái xe đã được cấp trước ngày Luật này có hiệu lực thi hành có nhu cầu đổi, cấp lại giấy phép lái xe thì thực hiện như sau:

**Gold: 36/2024/QH15 Điều 89 khoản 3 điểm m — ĐÍCH**

> m) Giấy phép lái xe hạng FD được đổi, cấp lại sang giấy phép lái xe hạng D2E và chứng chỉ điều khiển xe máy chuyên dùng cho người điều khiển máy kéo có trọng tải trên 3.500 kg;

---
## q643 · dieu_dai · dieu_dai · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Trong quy trình bổ nhiệm công chức lãnh đạo, quản lý, bước hội nghị cán bộ chủ chốt lấy ý kiến về những nhân sự nào?

*Đáp án nháp của mô hình:* Tổ chức lấy ý kiến của cán bộ chủ chốt theo danh sách nhân sự được giới thiệu tại bước trước.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 2 điểm c — ĐÍCH**

> Kết quả kiểm phiếu được công bố tại hội nghị này.
> d) Bước 4: Hội nghị cán bộ chủ chốt
> Tổ chức lấy ý kiến của cán bộ chủ chốt theo danh sách nhân sự được giới thiệu ở bước 3.

---
## q644 · dieu_dai · dieu_dai

Trạng thái: DỰ PHÒNG
Câu hỏi: Ở một tổ chức tín dụng, ai được coi là người điều hành trong cơ cấu quản lý?

*Đáp án nháp của mô hình:* Tổng giám đốc, Phó Tổng giám đốc, Kế toán trưởng, Giám đốc chi nhánh và các chức danh tương đương theo quy định tại Điều lệ của tổ chức tín dụng.


**Gold: 32/2024/QH15 Điều 4 — DẪN**

> Trong Luật này, các từ ngữ dưới đây được hiểu như sau:

**Gold: 32/2024/QH15 Điều 4 khoản 25 — ĐÍCH**

> 25. Người điều hành tổ chức tín dụng bao gồm Tổng giám đốc (Giám đốc), Phó Tổng giám đốc (Phó giám đốc), Kế toán trưởng, Giám đốc chi nhánh và các chức danh tương đương theo quy định tại Điều lệ của tổ chức tín dụng.

---
## q645 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Để bảo đảm trồng cây nào sống cây ấy trong phong trào trồng cây phân tán, các thôn bản và địa phương cần làm gì?

*Đáp án nháp của mô hình:* Cần xây dựng quy ước nội bộ tại các thôn, bản để đảm bảo cây trồng sống tốt và được bố trí hợp lý trong các chương trình dự án, đồng thời bảo đảm kinh phí cho việc trồng cây phân tán.


**Gold: 334/CT-TTg (đoạn)**

> Ở các thôn, bản cần xây dựng quy ước nội bộ để bảo đảm trồng cây nào sống tốt cây ấy.
> Các đơn vị, địa phương chủ động bố trí, lồng ghép trong các chương trình dự án của Trung ương và địa phương trên địa bàn, bảo đảm kinh phí cho trồng cây phân tán.

---
## q646 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Công an các địa phương cần làm gì để ngăn chặn gian lận trong kinh doanh xăng dầu và phân bón?

*Đáp án nháp của mô hình:* Công an các địa phương cần phối hợp với các lực lượng chuyên ngành để theo dõi, kiểm tra hoạt động sản xuất, chế biến, kinh doanh và phân phối xăng dầu, phân bón và vật tư phục vụ sản xuất nông nghiệp.


**Gold: 259/TB-VPCP (đoạn)**

> 3. Bộ Công an chỉ đạo công an các địa phương phối hợp với các lực lượng chuyên ngành trên địa bàn theo dõi, kiểm tra hoạt động sản xuất, chế biến, kinh doanh và phân phối xăng dầu, phân bón và vật tư phục vụ sản xuất nông nghiệp theo tinh thần chỉ đạo của Thủ tướng Chính phủ tại Chỉ thị số 28/2008/CT-TTg ngày 08 tháng 9 năm 2008.

---
## q647 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Thông tư mới có hiệu lực từ ngày nào?

*Đáp án nháp của mô hình:* Sau 15 ngày kể từ ngày đăng Công báo


**Gold: 15642/TC-PC (đoạn)**

> Các nội dung quy định tại Thông tư này được thực hiện từ niên độ ngân sách năm 2004; Thay thế Thông tư số 40/2001/TT-BTC ngày 5/6/2001 của Bộ Tài chính" thành đoạn: "Thông tư này có hiệu lực sau 15 ngày kể từ ngày đăng Công báo; Thay thế Thông tư số 40/2001/TT-BTC ngày 5/6/2001 của Bộ Tài chính".

---
## q648 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Từ nay đến hết năm 2010, cần trồng mới bao nhiêu ha rừng để đạt được các chỉ tiêu đã đề ra?

*Đáp án nháp của mô hình:* Gần 386.000 ha rừng


**Gold: 334/CT-TTg (đoạn)**

> Để hoàn thành các chỉ tiêu nhiệm vụ theo Nghị quyết số 73/2006/QH11 của Quốc hội, từ nay đến hết năm 2010 còn phải trồng mới gần 386.000 ha (trong đó: trồng rừng phòng hộ, đặc dụng 111.000 ha và rừng sản xuất 275.000 ha); tiếp tục khoanh nuôi tái sinh và khoán bảo vệ rừng. Thủ tướng Chính phủ yêu cầu lãnh đạo các Bộ, ngành và Chủ tịch Ủy ban nhân dân các tỉnh, thành phố trực thuộc Trung ương thực hiện tốt một số nội dung sau đây:

---
## q649 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Ai chịu trách nhiệm trước Thủ tướng Chính phủ về kết quả thực hiện kế hoạch trồng mới 5 triệu ha rừng tại mỗi địa phương?

*Đáp án nháp của mô hình:* Chủ tịch Ủy ban nhân dân tỉnh chịu trách nhiệm trước Thủ tướng Chính phủ về kết quả thực hiện kế hoạch trồng mới 5 triệu ha rừng đã được giao đến năm 2010 của địa phương mình.


**Gold: 334/CT-TTg (đoạn)**

> Chủ tịch Ủy ban nhân dân tỉnh chịu trách nhiệm trước Thủ tướng Chính phủ về kết quả thực hiện kế hoạch trồng mới 5 triệu ha rừng đã được giao đến năm 2010 của địa phương mình.

---
## q650 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Làm thế nào để kiểm soát hàng giả, hàng kém chất lượng trong lĩnh vực phân bón và vật tư nông nghiệp?

*Đáp án nháp của mô hình:* Bộ Công thương sẽ chủ trì rà soát quy hoạch sản xuất và phân phối, nâng cấp yêu cầu công nghệ, loại bỏ công nghệ lạc hậu, và xây dựng cơ chế tự kiểm soát để ngăn hàng giả, hàng kém chất lượng thâm nhập vào hệ thống.


**Gold: 259/TB-VPCP (đoạn)**

> - Bộ Công thương chủ trì, phối hợp với các Bộ, ngành liên quan rà soát lại quy hoạch các cơ sở sản xuất và các điều kiện sản xuất phân bón, vật tư nông nghiệp để điều chỉnh, nâng cấp các chỉ tiêu, yêu cầu công nghệ, điều kiện bảo đảm sản xuất nhằm loại bỏ các công nghệ sản xuất lạc hậu trong quá trình xét, cấp giấy chứng nhận đủ điều kiện sản xuất; thực hiện công tác quy hoạch hệ thống phân phối, đại lý, cửa hàng bán lẻ phân bón và vật tư nông nghiệp; tạo lập cơ chế hoạt động để bảo đảm hệ thống có khả năng tự kiểm soát chống hàng giả, hàng kém chất lượng thâm nhập vào hệ thống.

---
## q651 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Công văn này gửi đến những bộ, cơ quan nào và có mục đích gì?

*Đáp án nháp của mô hình:* Công văn được gửi đến Văn phòng Chính phủ và các bộ: Nội Vụ, Kế hoạch và Đầu tư, Lao động Thương binh và Xã hội, Tư pháp, với mục đích đính chính một thông tư của Bộ Tài chính.


**Gold: 15638/TC-PC (đoạn)**

> Kính gửi:
> - Văn phòng Chính phủ
> - Bộ Nội Vụ, Bộ Kế hoạch và Đầu tư, Bộ Lao động Thương binh và Xã hội, Bộ Tư pháp

---
## q652 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Trong mùa mưa lũ, cần làm gì để nâng cao nhận thức về an toàn hồ chứa cho các đơn vị quản lý?

*Đáp án nháp của mô hình:* Cần tổ chức tập huấn và sử dụng phương tiện thông tin đại chúng để tuyên truyền phương án phòng chống lũ và các thông tin liên quan đến an toàn hồ chứa.


**Gold: 242/CT-BNN-TL (đoạn)**

> 4. Tổ chức tập huấn, sử dụng các phương tiện thông tin đại chúng để tuyên truyền phương án phòng chống lũ cho các hồ chứa và các thông tin liên quan đến an toàn hồ chứa.

---
## q653 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Vì sao các hành vi sản xuất, kinh doanh phân bón, thuốc bảo vệ thực vật giả cần bị xử lý nghiêm khắc hơn?

*Đáp án nháp của mô hình:* Các hành vi này cần được nghiêm trị mạnh mẽ hơn vì gây bất an cho sản xuất nông nghiệp và tiêu dùng xã hội, gây tổn thất cho người sử dụng, đặc biệt là nông dân.


**Gold: 259/TB-VPCP (đoạn)**

> Tuy vậy các hành vi vi phạm nêu trên cần được nghiêm trị mạnh mẽ hơn vì chúng gây bất an cho sản xuất nông nghiệp và tiêu dùng xã hội, gây tổn thất cho người sử dụng, đặc biệt là nông dân.

---
## q654 · khong_co_dieu · doan

Trạng thái: XOÁ
Câu hỏi: Tôi muốn biết việc điều chỉnh về một quyết định liên quan đến danh mục văn bản quy phạm pháp luật do Bộ Tài chính ban hành thì hiện nay đang được cập nhật như thế nào?

*Đáp án nháp của mô hình:* Việc điều chỉnh là tại điểm 114, trong danh mục quy định, từ Quyết định số 214/2003/QĐ-BTC được sửa đổi thành Quyết định số 225/2003/QĐ-BTC.


**Gold: 9367 TC/PC (đoạn)**

> - Tại điểm 114 theo số thứ tự tại Danh mục quy định Quyết định số 214/2003/QĐ-BTC, nay xin đọc là Quyết định số 225/2003/QĐ-BTC.

---
## q655 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi giải quyết cho trẻ em làm con nuôi người nước ngoài tại Việt Nam, cơ quan chức năng phải bảo đảm và kiểm tra những gì?

*Đáp án nháp của mô hình:* Cần thực hiện đúng trình tự, thủ tục theo quy định pháp luật và kiểm tra chặt chẽ hồ sơ của người xin nhận con nuôi cũng như hồ sơ của trẻ em được giới thiệu làm con nuôi.


**Gold: 1408/CT-TTg (đoạn)**

> Bảo đảm việc giới thiệu, giải quyết cho trẻ em làm con nuôi người nước ngoài tại Việt Nam đúng thẩm quyền, trình tự, thủ tục theo quy định của pháp luật hiện hành; kiểm tra chặt chẽ hồ sơ của người xin nhận con nuôi và hồ sơ của trẻ em được giới thiệu làm con nuôi người nước ngoài theo đúng quy định của pháp luật hiện hành.

---
## q656 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Trong mùa mưa lũ, doanh nghiệp và cơ quan quản lý cần làm gì để đảm bảo an toàn cho các hồ chứa lớn?

*Đáp án nháp của mô hình:* Cần rà soát và bổ sung các quy định, quy trình điều tiết hồ, xây dựng phương án phòng chống lũ và phương án di dân cho vùng hạ du đập trước khi trình cấp có thẩm quyền phê duyệt.


**Gold: 242/CT-BNN-TL (đoạn)**

> 3. Rà soát, bổ sung các quy định, quy trình điều tiết hồ, quy trình vận hành hệ thống, xây dựng phương án phòng chống lũ (kể cả phương án di dân vùng hạ du đập) cho các hồ chứa lớn và các hồ có nguy cơ mất an toàn trình cấp có thẩm quyền phê duyệt.

---
## q657 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Cuộc họp về ứng dụng công nghệ thông tin trong hoạt động của cơ quan nhà nước có đại diện những bộ, ngành nào cùng dự?

*Đáp án nháp của mô hình:* Đại diện lãnh đạo các Bộ: Thông tin và Truyền thông, Tài chính, Kế hoạch và Đầu tư, Nội vụ, Văn phòng Chính phủ và đồng chí Đỗ Trung Tá, Phái viên của Thủ tướng Chính phủ.


**Gold: 05/TB-VPCP (đoạn)**

> Cùng dự có đại diện lãnh đạo các Bộ: Thông tin và Truyền thông, Tài chính, Kế hoạch và Đầu tư, Nội vụ, Văn phòng Chính phủ và đồng chí Đỗ Trung Tá, Phái viên của Thủ tướng Chính phủ về công nghệ thông tin.

---
## q658 · khong_co_dieu · doan

Trạng thái: XOÁ
Câu hỏi: UBND các tỉnh, thành phố và các cơ quan tài chính, hải quan tại địa phương cần làm gì theo công văn này?

*Đáp án nháp của mô hình:* Các đơn vị được yêu cầu thực hiện việc đính chính thông tư của Bộ Tài chính về vấn đề quản lý thuế và hải quan tại địa phương.


**Gold: 15638/TC-PC (đoạn)**

> - UBND các tỉnh, thành phố trực thuộc Trung ương- Sở Tài chính, KBNN, Cục Hải quan các tỉnh, thành phố trực thuộc TƯ

---
## q659 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong năm 2010, cần làm gì để có cơ sở đánh giá tình hình thực hiện pháp luật và chính sách về bảo vệ, chăm sóc trẻ em?

*Đáp án nháp của mô hình:* Xây dựng cơ sở dữ liệu chuyên ngành về bảo vệ và chăm sóc trẻ em


**Gold: 1408/CT-TTg (đoạn)**

> Nghiên cứu, hoàn thành trong năm 2010 việc xây dựng cơ sở dữ liệu chuyên ngành về bảo vệ và chăm sóc trẻ em, làm cơ sở để đánh giá tình hình thực hiện pháp luật, chính sách về bảo vệ, chăm sóc trẻ em và Công ước quốc tế về quyền trẻ em.

---
## q660 · khong_co_dieu · doan

Trạng thái: XOÁ
Câu hỏi: Trong các tháng cuối năm 2013, cần làm gì để đảm bảo hoàn thành nhiệm vụ thu ngân sách nhà nước?

*Đáp án nháp của mô hình:* Cần tăng cường công tác thu ngân sách nhà nước để phấn đấu hoàn thành nhiệm vụ thu ngân sách năm 2013.


**Gold: 04/CT-BTC (đoạn)**

> 1. Tăng cường công tác thu ngân sách nhà nước, phấn đấu hoàn thành nhiệm vụ thu NSNN năm 2013

---
## q661 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: XOÁ
Câu hỏi: Người kinh doanh bán các mặt hàng nào dưới đây phải nộp thuế giá trị gia tăng với mức thuế suất 10%?

*Đáp án nháp của mô hình:* Các mặt hàng được quy định trong văn bản áp dụng thuế suất 10% theo Thông tư 122/2000/TT-BTC


**Gold: 8159/TC/TCT (đoạn)**

> Vấn đề này, Bộ Tài chính hướng dẫn cụ thể như sau:
> 1. Theo qui định tại Thông tư số 122/2000/TT-BTC ngày 29/12/2000 của Bộ Tài chính hướng dẫn thi hành Nghị định số 79/2000/NĐ-CP ngày 29/12/2000 của Chính phủ qui định chi tiết thi hành Luật thuế GTGT thì các mặt hàng nêu trên áp dụng thuế suất thuế GTGT là 10%.

---
## q662 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Khi các đơn vị gặp vướng mắc trong thực hiện hướng dẫn về thuế giá trị gia tăng của Bộ Tài chính thì phản ánh về đâu?

*Đáp án nháp của mô hình:* Các đơn vị cần phản ánh kịp thời về Bộ Tài chính hoặc Tổng cục Thuế để được nghiên cứu và hướng dẫn bổ sung.


**Gold: 8159/TC/TCT (đoạn)**

> Trong quá trình thực hiện nếu có vướng mắc, đề nghị các đơn vị phản ánh kịp thời về Bộ Tài chính (Tổng cục Thuế) để nghiên cứu hướng dẫn bổ sung.

---
## q663 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Bộ Tài chính đính chính thông tư hướng dẫn về thuế vì lý do gì và sai sót nằm ở phần nào?

*Đáp án nháp của mô hình:* Có sai sót tại Khoản 1 Mục C của Thông tư khi xây dựng và ban hành.


**Gold: 15638/TC-PC (đoạn)**

> Trong quá trình xây dựng và ban hành văn bản nêu trên đã có một số sai sót tại Khoản 1 Mục C của Thông tư.

---
## q664 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Cơ quan nào được giao chủ trì các công việc nhằm bảo đảm ứng dụng công nghệ thông tin trong hoạt động của cơ quan nhà nước thành công?

*Đáp án nháp của mô hình:* Chủ trì thực hiện các công việc nhằm đảm bảo công tác ứng dụng công nghệ thông tin trong hoạt động của cơ quan nhà nước đạt hiệu quả.


**Gold: 05/TB-VPCP (đoạn)**

> 3. Để bảo đảm công tác ứng dụng công nghệ thông tin trong hoạt động của cơ quan nhà nước thành công, giao Bộ Thông tin và Truyền thông chủ trì thực hiện các công việc sau:

---
## q665 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi cưỡng chế nợ thuế mà vẫn chưa thu đủ tiền thuế nợ của doanh nghiệp thì cơ quan thuế, hải quan áp dụng tiếp những biện pháp gì?

*Đáp án nháp của mô hình:* Sẽ dừng làm thủ tục hải quan đối với hàng hóa nhập khẩu, xuất khẩu; buộc doanh nghiệp ngừng phát hành hóa đơn; kê biên và bán đấu giá tài sản nếu có; đồng thời thu tiền hoặc tài sản khác từ đối tượng bị cưỡng chế khi bị tổ chức, cá nhân khác nắm giữ.


**Gold: 04/CT-BTC (đoạn)**

> Trường hợp chưa thu đủ tiền thuế nợ thì dừng làm thủ tục hải quan đối với hàng hóa xuất khẩu, nhập khẩu; Buộc doanh nghiệp ngừng phát hành hóa đơn bán hàng, thông báo hóa đơn không còn giá trị sử dụng; Kê biên tài sản, bán đấu giá tài sản kê biên; thu tiền, tài sản khác của đối tượng bị cưỡng chế do tổ chức, cá nhân khác đang nắm giữ.

---
## q666 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Đối với cán bộ làm công tác bảo vệ, chăm sóc trẻ em các cấp, cần hướng dẫn những nội dung gì theo quy định của pháp luật?

*Đáp án nháp của mô hình:* Cán bộ cần được hướng dẫn về các tiêu chuẩn, chế độ, chuyên môn và nghiệp vụ theo quy định của pháp luật.


**Gold: 1408/CT-TTg (đoạn)**

> đ) Hướng dẫn về các tiêu chuẩn, chế độ, chuyên môn, nghiệp vụ đối với cán bộ làm công tác bảo vệ, chăm sóc trẻ em các cấp theo quy định của pháp luật;

---
## q667 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi địa phương đã dùng hết các biện pháp mà vẫn không bảo đảm cân đối ngân sách địa phương thì phải xử lý thế nào?

*Đáp án nháp của mô hình:* Cần báo cáo kịp thời về Bộ Tài chính để tổng hợp và trình Thủ tướng Chính phủ xem xét, xử lý.


**Gold: 04/CT-BTC (đoạn)**

> Trường hợp đã sử dụng hết các biện pháp mà vẫn không đảm bảo được cân đối NSĐP thì báo cáo kịp thời về Bộ Tài chính để tổng hợp, trình Thủ tướng Chính phủ xem xét, xử lý.

---
## q668 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Trong thời gian cuối năm 2013, cơ quan nào cần phối hợp để xử lý các trường hợp trốn lậu thuế hoặc buôn lậu?

*Đáp án nháp của mô hình:* Tổng cục Thuế và Tổng cục Hải quan cần phối hợp với các cơ quan bảo vệ pháp luật như công an, kiểm sát để xử lý kịp thời các trường hợp vi phạm về thuế và hải quan.


**Gold: 04/CT-BTC (đoạn)**

> 1.13. Tổng cục Thuế, Tổng cục Hải quan chủ động phối hợp chặt chẽ với các cơ quan bảo vệ pháp luật (công an, kiểm sát,…) để xử lý kịp thời, nghiêm minh các trường hợp vi phạm pháp luật về thuế, hải quan như gian lận, trốn lậu thuế, chuyển giá, buôn lậu v.v.. theo đúng quy định của pháp luật, kể cả việc xử lý cán bộ thuế, hải quan có vi phạm (nếu có).

---
## q669 · khong_co_dieu · doan · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong kế hoạch ứng dụng công nghệ thông tin trong cơ quan nhà nước giai đoạn 2009 - 2010, các địa phương được chọn làm điểm cần lưu ý những gì?

*Đáp án nháp của mô hình:* Cần xác định rõ lộ trình và tiến độ triển khai cho từng địa phương điểm, đồng thời từng bước đánh giá, rút kinh nghiệm để áp dụng cho các địa phương khác.


**Gold: 05/TB-VPCP (đoạn)**

> Kế hoạch 2009 - 2010 cần tiếp thu đầy đủ ý kiến chỉ đạo của Phó Thủ tướng, ý kiến góp ý của các cơ quan, lưu ý thêm các vấn đề sau:
> - Xác định rõ các Bộ, địa phương được chọn làm mô hình điểm. Với các địa phương được lựa chọn làm điểm, cần xác định rõ lộ trình và tiến độ triển khai, từng bước đánh giá rút kinh nghiệm chỉ đạo của các địa phương khác.

---
## q670 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Tại sao Bộ Tài chính cần đính chính Quyết định về danh mục văn bản quy phạm pháp luật?

*Đáp án nháp của mô hình:* Vì trong quá trình biên tập đã có sơ suất, nên cần đính chính để điều chỉnh nội dung về thời hạn hiệu lực của danh mục văn bản quy phạm pháp luật.


**Gold: 9367 TC/PC (đoạn)**

> Do sơ xuất trong khâu biên tập, Bộ Tài chính xin đính chính Quyết định số 57/2004/QĐ-BTC ngày 28/6/2004 về công bố Danh mục văn bản quy phạm pháp luật do Bộ Tài chính ban hành đến 31/12/2003 hết hiệu lực pháp luật (in tại công báo số 47 + 48 ngày 24/7/2004, có hiệu lực từ ngày 8/8/2004) như sau:

---
## q671 · khong_co_dieu · doan

Trạng thái: GIỮ
Câu hỏi: Làm thế nào để giảm số lượng trẻ em lang thang và bị bỏ rơi trong xã hội?

*Đáp án nháp của mô hình:* Bằng cách tăng cường tuyên truyền, vận động nhân dân và thực hiện các chính sách hỗ trợ cho trẻ em có hoàn cảnh đặc biệt, đặc biệt là trẻ em trong các hộ gia đình nghèo.


**Gold: 1408/CT-TTg (đoạn)**

> c) Tiếp tục đẩy mạnh công tác tuyên truyền, vận động nhân dân thực hiện chủ trương của Đảng, pháp luật của Nhà nước về bảo vệ và chăm sóc trẻ em; thực hiện tốt các chính sách hiện hành đối với trẻ em có hoàn cảnh đặc biệt, trẻ em trong các hộ gia đình nghèo để giảm mạnh số lượng trẻ em lang thang, bị lạm dụng sức lao động, mồ côi không nơi nương tựa, bị bỏ rơi, bị khuyết tật, tàn tật, nhiễm HIV, bị tai nạn, thương tích, là nạn nhân của bạo lực; đảm bảo cung cấp đầy đủ và có chất lượng các dịch vụ chăm sóc và bảo vệ trẻ em;

---
## q672 · khong_co_dieu · doan

Trạng thái: XOÁ
Câu hỏi: Có cần điều chỉnh gì trong quá trình thực hiện Thông tư của Bộ Tài chính không?

*Đáp án nháp của mô hình:* Có cần điều chỉnh trong quá trình thực hiện Thông tư để các cơ quan biết và thực hiện đúng theo hướng dẫn mới.


**Gold: 15642/TC-PC (đoạn)**

> Bộ Tài chính thông báo để các cơ quan biết và điều chỉnh trong quá trình thực hiện Thông tư.

---
## q673 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong quy trình bổ nhiệm công chức lãnh đạo, quản lý, bước đầu tiên là gì?

*Đáp án nháp của mô hình:* Là tổ chức hội nghị tập thể lãnh đạo để thảo luận và quyết định việc tuyển dụng.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 2**

> Thành phần triệu tập thực hiện theo quy định tại khoản này.
> a) Bước 1: Hội nghị tập thể lãnh đạo (lần 1)

---
## q674 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Sau khi phê duyệt bổ sung đề án, Bộ Công Thương sẽ làm gì trong vòng 3 ngày làm việc?

*Đáp án nháp của mô hình:* Bộ Công Thương sẽ công bố đến các đơn vị liên quan và thông báo về các đề án không được phê duyệt.


**Gold: 230/2026/NĐ-CP Điều 5**

> Trong vòng 03 ngày làm việc kể từ ngày ban hành quyết định phê duyệt bổ sung đề án, Bộ Công Thương công bố đến các đơn vị chủ trì, các bộ, cơ quan ngang bộ, Ủy ban nhân dân cấp tỉnh và các cơ quan quản lý nhà nước có liên quan, đồng thời thông báo về các đề án không được phê duyệt.".

---
## q675 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu một giám định viên tư pháp là công chức hay viên chức thì cần điều kiện gì để thực hiện công việc?

*Đáp án nháp của mô hình:* Phải được sự chấp thuận của cơ quan, tổ chức quản lý trực tiếp.


**Gold: 56/2020/QH14 Điều 1 khoản 6 điểm g**

> Trường hợp giám định viên tư pháp là công chức, viên chức, sĩ quan quân đội, sĩ quan công an nhân dân, quân nhân chuyên nghiệp, công nhân quốc phòng thì phải được sự chấp thuận của cơ quan, tổ chức quản lý trực tiếp;

---
## q676 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi bán hàng hóa có nhiều thuế suất khác nhau, cần làm gì để đảm bảo tuân thủ quy định về hóa đơn điện tử?

*Đáp án nháp của mô hình:* Phải lập bảng kê riêng cho từng nhóm hàng hóa theo từng thuế suất.


**Gold: 254/2026/NĐ-CP Điều 6 khoản 3 điểm d**

> Trường hợp hàng hóa bán ra có thuế suất thuế giá trị gia tăng khác nhau phải lập bảng kê riêng cho hàng hóa bán ra theo từng nhóm thuế suất.

---
## q677 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi người nộp thuế chuyển địa điểm sang địa bàn do cơ quan thuế khác quản lý, hồ sơ nộp tại cơ quan thuế nơi chuyển đi gồm những gì?

*Đáp án nháp của mô hình:* Người nộp thuế cần nộp tờ khai điều chỉnh, bổ sung thông tin đăng ký thuế mẫu số 08-MST.


**Gold: 40/2025/TT-BTC Điều 10 khoản 2 điểm a**

> Hồ sơ nộp tại cơ quan thuế nơi chuyển đi, gồm: Tờ khai điều chỉnh, bổ sung thông tin đăng ký thuế mẫu số 08-MST ban hành kèm theo Thông tư này.

---
## q678 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi thực hiện các dự án đầu tư hoặc hoạt động kinh tế - xã hội ở ngoài vùng đệm của khu di sản thế giới, cần phải tuân thủ điều gì?

*Đáp án nháp của mô hình:* Phải tuân thủ quy định và hướng dẫn của UNESCO


**Gold: 45/2024/QH15 Điều 30 khoản 1**

> Đối với dự án đầu tư xây dựng, xây dựng công trình, nhà ở riêng lẻ, sử dụng khu vực biển để thực hiện hoạt động khai thác, sử dụng tài nguyên biển, thực hiện hoạt động kinh tế - xã hội nằm ngoài vùng đệm của khu vực di sản thế giới, còn phải tuân thủ quy định, hướng dẫn của UNESCO.

---
## q679 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi một dự án đầu tư công được chuyển đổi thành dự án đối tác công tư, thì cần thực hiện theo quy trình nào?

*Đáp án nháp của mô hình:* Cần thực hiện theo quy trình quy định tùy theo mức độ quan trọng, quy mô và tính chất của dự án.


**Gold: 90/2025/QH15 Điều 2 khoản 6**

> Việc tổ chức thi tuyển phương án kiến trúc thực hiện theo quy định của pháp luật về kiến trúc.
> 7. Dự án đầu tư công thuộc kế hoạch đầu tư công được xem xét chuyển đổi thành dự án PPP thì căn cứ mức độ quan trọng, quy mô, tính chất dự án để thực hiện theo quy trình quy định tại các khoản 1, 2, 3, 4 và 5 Điều này.

---
## q680 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi công chức kết thúc thời gian biệt phái thì sẽ làm gì?

*Đáp án nháp của mô hình:* Công chức sẽ trở về đơn vị cũ công tác.


**Gold: 300/2026/NĐ-CP Điều 10 khoản 2**

> Khi kết thúc thời gian biệt phái, công chức trở về đơn vị cũ công tác.

---
## q681 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Với dự án đối tác công tư trong lĩnh vực đường bộ, ai quyết định việc áp dụng chia sẻ phần giảm doanh thu và tỷ lệ chia sẻ?

*Đáp án nháp của mô hình:* Có, người có thẩm quyền như Bộ trưởng hoặc Chủ tịch Ủy ban nhân dân cấp tỉnh được quyết định việc chia sẻ phần giảm doanh thu và tỷ lệ chia sẻ theo quy định của Chính phủ, với điều kiện đảm bảo công bằng, minh bạch và không làm phát sinh tăng phí sử dụng dịch vụ đường bộ hay thời gian thu phí theo hợp đồng đã ký.


**Gold: 90/2025/QH15 Điều 2 khoản 8 điểm e**

> Bộ trưởng, Chủ tịch Ủy ban nhân dân cấp tỉnh quyết định việc áp dụng chia sẻ phần giảm doanh thu và tỷ lệ chia sẻ đối với dự án do mình phê duyệt theo quy định của Chính phủ, bảo đảm công bằng, minh bạch, không làm phát sinh tăng phí sử dụng dịch vụ đường bộ và thời gian thu phí theo hợp đồng đã ký.

---
## q682 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi Tổng cục Thuế chủ động chấm dứt kết nối với tổ chức cung cấp dịch vụ T-VAN, người nộp thuế đang giao dịch qua tổ chức đó được thông báo bằng cách nào?

*Đáp án nháp của mô hình:* Có, người nộp thuế sẽ không còn được kết nối với cơ quan thuế qua phương thức T- VAN do Tổng cục Thuế đã chủ động chấm dứt kết nối.


**Gold: 19/2021/TT-BTC Điều 41 khoản 5 điểm b**

> Đồng thời, Tổng cục Thuế gửi thông báo qua Cổng thông tin điện tử cho người nộp thuế đang thực hiện giao dịch với cơ quan thuế bằng phương thức điện tử qua tổ chức cung cấp dịch vụ T- VAN bị Tổng cục Thuế chủ động chấm dứt kết nối được biết.

---
## q683 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi bán hàng, người bán cần làm gì với hóa đơn sau khi đã lập xong?

*Đáp án nháp của mô hình:* Người bán phải gửi hóa đơn cho người mua và gửi bản sao cho cơ quan thuế trong vòng ngày làm việc tiếp theo kể từ ngày lập hóa đơn.


**Gold: 254/2026/NĐ-CP Điều 16 khoản 3 điểm a**

> Người bán sau khi lập đầy đủ các nội dung trên hóa đơn theo quy định gửi hóa đơn cho người mua và đồng thời gửi hóa đơn cho cơ quan thuế chậm nhất là ngày làm việc tiếp theo kể từ thời điểm lập hóa đơn.

---
## q684 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong quy trình bổ nhiệm công chức lãnh đạo, quản lý, đại diện bộ phận tham mưu về tổ chức, cán bộ có được bỏ phiếu không?

*Đáp án nháp của mô hình:* Đại diện tham dự các bước thảo luận, đề xuất nhưng không có quyền bỏ phiếu, trừ những trường hợp được phép bỏ phiếu.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 2**

> Đại diện cơ quan hoặc bộ phận tham mưu về tổ chức, cán bộ tham dự các bước nhưng không bỏ phiếu (trừ trường hợp thuộc thành phần bỏ phiếu).

---
## q685 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi thực hiện hạch toán thu ngân sách tại các công trình trong cùng tỉnh, chi cục thuế phối hợp với cơ quan nào để tham mưu quyết định phân bổ hạch toán theo địa bàn cấp xã?

*Đáp án nháp của mô hình:* Chi cục Thuế phối hợp với Sở Tài chính để tham mưu cho Hội đồng nhân dân và Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương quyết định phân bổ hạch toán thu ngân sách theo địa bàn cấp xã.


**Gold: 40/2025/TT-BTC Điều 1 khoản 6**

> Trường hợp công trình trong cùng tỉnh, thành phố trực thuộc trung ương (gồm: công trình liên xã, phường, đặc khu và công trình ở xã, phường, đặc khu khác với nơi nhà thầu đóng trụ sở), Chi cục Thuế khu vực phối hợp với Sở Tài chính tham mưu cho Hội đồng nhân dân, Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương quyết định phân bổ hạch toán thu ngân sách nhà nước theo địa bàn cấp xã."

---
## q686 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi đánh giá năng lực thực tế tổ chức đăng ký chỉ định giám định máy móc, thiết bị đã qua sử dụng, đoàn đánh giá phải đáp ứng yêu cầu gì về đào tạo?

*Đáp án nháp của mô hình:* Thành viên trong đoàn đánh giá phải được đào tạo về hệ thống quản lý phù hợp với từng loại hình tổ chức giám định đã đăng ký chỉ định.


**Gold: 56/2026/TT-BKHCN Điều 12 khoản 4 điểm a**

> Chuyên gia hoặc ít nhất 01 thành viên đoàn đánh giá năng lực thực tế phải được đào tạo về hệ thống quản lý tương ứng với từng loại hình tổ chức giám định đăng ký chỉ định.

---
## q687 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu tôi không đồng ý với quyết định giải quyết của Chánh án Tòa án nhân dân cấp cao, tôi có thể khiếu nại đến ai và trong bao lâu?

*Đáp án nháp của mô hình:* Người khiếu nại có thể khiếu nại đến Chánh án Tòa án nhân dân tối cao trong thời hạn 03 ngày kể từ ngày nhận được quyết định, và cơ quan này sẽ xem xét, giải quyết trong thời hạn 15 ngày.


**Gold: 101/2015/QH13 Điều 477 khoản 2**

> Nếu không đồng ý với quyết định giải quyết của Chánh án Tòa án nhân dân cấp cao thì trong thời hạn 03 ngày kể từ ngày nhận được quyết định giải quyết khiếu nại, người khiếu nại có quyền khiếu nại đến Chánh án Tòa án nhân dân tối cao xem xét, giải quyết trong thời hạn 15 ngày.

---
## q688 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong hồ sơ liên quan đến giám định máy móc, thiết bị, dây chuyền công nghệ đã qua sử dụng, các văn bản, tài liệu có phải dịch sang tiếng Việt không?

*Đáp án nháp của mô hình:* Các văn bản và tài liệu trong hồ sơ phải được dịch sang tiếng Việt.


**Gold: 56/2026/TT-BKHCN Điều 12 khoản 3 điểm b**

> Các văn bản và tài liệu trong hồ sơ phải được dịch sang tiếng Việt.

---
## q689 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi mua tài sản để cho thuê và không phải chịu thuế giá trị gia tăng hoặc không có hóa đơn, chứng từ liên quan đến thuế giá trị gia tăng, thì khi lập hóa đơn cần ghi thuế giá trị gia tăng không?

*Đáp án nháp của mô hình:* Khi lập hóa đơn không được ghi thuế giá trị gia tăng.


**Gold: 254/2026/NĐ-CP Điều 6 khoản 3 điểm g**

> Các trường hợp tài sản mua để cho thuê thuộc đối tượng không chịu thuế giá trị gia tăng hoặc không có hóa đơn giá trị gia tăng hoặc không có chứng từ nộp thuế giá trị gia tăng ở khâu nhập khẩu thì khi lập hóa đơn không được thể hiện thuế giá trị gia tăng trên hóa đơn;

---
## q690 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi Tổng cục Thuế chủ động tạm ngừng hoặc chấm dứt kết nối với tổ chức tham gia kết nối trao đổi thông tin về thuế thì phải thông báo và công bố như thế nào?

*Đáp án nháp của mô hình:* Tổng cục Thuế sẽ gửi văn bản thông báo cho doanh nghiệp và doanh nghiệp cần ngừng kết nối với hệ thống, đồng thời thông tin này sẽ được công bố công khai trên trang thông tin điện tử của Tổng cục Thuế.


**Gold: 21/VBHN-BTC Điều 38 khoản 3 điểm e**

> Khi chủ động tạm ngừng/chấm dứt kết nối, Tổng cục Thuế có văn bản gửi cho tổ chức đã tham gia kết nối được biết và thực hiện ngừng kết nối với hệ thống trao đổi thông tin của tổ chức, đồng thời công bố công khai trên Trang thông tin điện tử (www.gdt.gov.vn) và Cổng thông tin điện tử của Tổng cục thuế.

---
## q691 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi nộp hồ sơ khai thuế kèm theo tài liệu bằng cách gửi trực tiếp hoặc qua bưu chính, thời điểm nào được coi là thời điểm xác nhận nộp hồ sơ?

*Đáp án nháp của mô hình:* Thời điểm xác nhận nộp hồ sơ khai thuế được tính từ ngày người nộp thuế hoàn thành việc nộp đầy đủ hồ sơ theo quy định.


**Gold: 21/VBHN-BTC Điều 8 khoản 1 điểm b**

> Riêng đối với hồ sơ khai thuế có bao gồm tài liệu kèm theo được nộp trực tiếp hoặc gửi qua đường bưu chính: Thời điểm xác nhận nộp hồ sơ khai thuế được tính theo ngày người nộp thuế hoàn thành việc nộp đầy đủ hồ sơ theo quy định.

---
## q692 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong quy trình bổ nhiệm công chức lãnh đạo, quản lý, tỷ lệ phiếu giới thiệu ở các bước được tính trên cơ sở nào?

*Đáp án nháp của mô hình:* Tỷ lệ phiếu giới thiệu tại bước 1, 2 và 4 được tính trên tổng số người được triệu tập, còn tại bước 3 được tính trên tổng số người có mặt tại Hội nghị.


**Gold: 10/2026/VBHN-NĐ-BNV Điều 33 khoản 2 điểm a**

> Tỷ lệ phiếu giới thiệu tại bước 1, bước 2, bước 4 được tính trên tổng số người triệu tập; tỷ lệ phiếu giới thiệu tại bước 3 được tính trên tổng số người triệu tập có mặt tại Hội nghị.

---
## q693 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi xác định doanh thu của dự án đầu tư theo luật thuế, những khoản doanh thu nào không được tính vào?

*Đáp án nháp của mô hình:* Doanh thu phát sinh trong giai đoạn chạy thử, doanh thu hoạt động tài chính và doanh thu từ thanh lý nguyên vật liệu của dự án đầu tư không được tính vào doanh thu để áp dụng thuế giá trị gia tăng.


**Gold: 114/VBHN-VPQH Điều 15 khoản 2 điểm a**

> Doanh thu quy định tại khoản này không bao gồm doanh thu phát sinh trong giai đoạn chạy thử, doanh thu hoạt động tài chính, thanh lý nguyên vật liệu của dự án đầu tư;

---
## q694 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi ủy quyền thực hiện nhiệm vụ trong quản lý công chức, những nội dung nào không được ủy quyền?

*Đáp án nháp của mô hình:* Công chức chỉ được ủy quyền thực hiện những nhiệm vụ mà pháp luật cho phép ủy quyền, không được ủy quyền đối với những nội dung pháp luật không cho phép.


**Gold: 300/2026/NĐ-CP Điều 31 khoản 3**

> Việc ủy quyền thực hiện theo quy định của pháp luật; không thực hiện ủy quyền đối với những nội dung quy định của pháp luật không cho phép ủy quyền.".

---
## q695 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong giới hạn trách nhiệm của chủ tàu biển, phần tiền dùng bồi thường tổn thất về tính mạng, thương tích được tính theo đơn giá nào?

*Đáp án nháp của mô hình:* Số tiền bồi thường cho tổn thất liên quan đến tính mạng, thương tích và các tổn hại về sức khỏe của con người được tính theo đơn giá tương đương hai nghìn một trăm Frăng vàng cho mỗi tấn đăng ký dung tích toàn phần, còn lại dùng để bồi thường mất mát hoặc hư hỏng tài sản.


**Gold: 42-LCT/HĐNN8 Điều 196**

> Trong đó, tổng số tiền tính theo đơn giá tương đương hai nghìn một trăm Frăng vàng cho mỗi tấn đăng ký dung tích toàn phần (GRT) dùng để bồi thường tổn thất liên quan tính mạng, thương tích và các tổn hại khác về sức khoẻ con người; số còn lại dùng để bồi thường mất mát, hư hỏng tài sản.

---
## q696 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong quy trình bổ nhiệm công chức lãnh đạo, quản lý, một người tham dự với hai chức vụ khác nhau thì được bỏ mấy phiếu và tính là mấy người triệu tập?

*Đáp án nháp của mô hình:* Chỉ được tính là 01 người trong danh sách triệu tập


**Gold: 10/2026/VBHN-NĐ-BNV Điều 33 khoản 2 điểm a**

> Đại diện cơ quan, bộ phận tham mưu về tổ chức cán bộ tham dự các bước nhưng không bỏ phiếu (trừ trường hợp thuộc thành phần bỏ phiếu).
> Trường hợp 01 người tham dự với 2 chức vụ, chức danh khác nhau thì chỉ được bỏ 01 phiếu và chỉ tính là 01 người trong danh sách triệu tập.

---
## q697 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi bổ nhiệm công chức, nếu nhân sự đủ tiêu chuẩn nhưng nơi đang công tác, nơi dự kiến bổ nhiệm hoặc chính nhân sự còn ý kiến khác nhau thì xử lý thế nào?

*Đáp án nháp của mô hình:* Cơ quan tham mưu về tổ chức, cán bộ phải báo cáo đầy đủ các ý kiến và trình lên cấp có thẩm quyền xem xét, quyết định.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 3**

> Trường hợp nhân sự bảo đảm tiêu chuẩn, điều kiện theo quy định nhưng cơ quan, tổ chức, đơn vị (nơi nhân sự đang công tác hoặc nơi dự kiến bổ nhiệm) hoặc nhân sự được dự kiến bổ nhiệm còn có ý kiến khác nhau, chưa thống nhất thì cơ quan, bộ phận tham mưu về tổ chức, cán bộ báo cáo đầy đủ các ý kiến và trình cấp có thẩm quyền xem xét, quyết định.

---
## q698 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Khi bồi thường hàng hóa vận chuyển bằng đường biển bị mất mát, hư hỏng, giá trị hàng hóa được xác định căn cứ vào đâu?

*Đáp án nháp của mô hình:* Giá trị hàng hóa được xác định theo giá giao dịch thương mại tại nơi và thời điểm dỡ hàng như đã thỏa thuận trong hợp đồng, nếu không xác định được thì dùng giá thị trường làm căn cứ.


**Gold: 42-LCT/HĐNN8 Điều 110**

> Tổng số tiền bồi thường được xác định trên cơ sở tham khảo giá trị hàng hoá đó tại nơi và thời điểm dỡ hàng quy định trong hợp đồng hoặc lẽ ra phải được dỡ hàng.
> Giá trị của hàng hoá được xác định theo giá giao dịch thương mại, nếu không xác định được giá đó, thì xác định theo giá thị trường.

---
## q699 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Với dự án đầu tư, thời điểm nào được coi là thời điểm phát sinh doanh thu?

*Đáp án nháp của mô hình:* Thời điểm phát sinh doanh thu là ngày dự án đầu tư được thực hiện hoặc ngày giai đoạn, hạng mục đầu tư hoàn thành.


**Gold: 114/VBHN-VPQH Điều 15 khoản 2 điểm a**

> Ngày dự án đầu tư hoặc ngày giai đoạn, hạng mục đầu tư hoàn thành là ngày phát sinh doanh thu của dự án đầu tư hoặc ngày phát sinh doanh thu của giai đoạn, hạng mục đầu tư.

---
## q700 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu sau khi sắp xếp, xử lý vẫn còn thiếu xe ô tô chuyên dùng theo tiêu chuẩn, thì có thể làm gì tiếp theo?

*Đáp án nháp của mô hình:* Có thể thực hiện việc giao, điều chuyển hoặc mua mới xe ô tô theo quy định của pháp luật.


**Gold: 379/2026/NĐ-CP Điều 38 khoản 1 điểm b**

> Trường hợp sau khi thực hiện sắp xếp, xử lý mà còn thiếu xe ô tô chuyên dùng theo tiêu chuẩn, định mức thì thực hiện việc giao, điều chuyển, mua mới xe ô tô theo quy định của pháp luật.

---
## q701 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Trong lĩnh vực vận tải, Bộ Xây dựng giao đơn vị chức năng tham mưu những cơ chế, chính sách gì về vận tải công cộng và tiết kiệm nhiên liệu?

*Đáp án nháp của mô hình:* Có, nên khuyến khích phát triển vận tải công cộng và thực hiện các biện pháp điều tiết nhu cầu vận tải giữa các phương thức, đồng thời hạn chế sử dụng phương tiện có năng lực thông qua thấp và tiêu tốn nhiều nhiên liệu, để thúc đẩy phát triển phương thức vận tải tiết kiệm năng lượng.


**Gold: 09/2025/TT-BXD Điều 30 khoản 2**

> Tham mưu, đề xuất cơ chế, chính sách khuyến khích phát triển vận tải công cộng; các biện pháp điều tiết nhu cầu vận tải giữa các phương thức vận tải; hạn chế phương tiện có năng lực thông qua thấp, tiêu tốn nhiều nhiên liệu; thúc đẩy phát triển phương thức vận tải sử dụng năng lượng tiết kiệm và hiệu quả.
> 3. Cục Đăng kiểm Việt Nam

---
## q702 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: GIỮ
Câu hỏi: Nếu một trường dự bị đại học bị thu hồi quyết định thành lập thì việc giải thể trường sẽ được thực hiện như thế nào?

*Đáp án nháp của mô hình:* Bộ Giáo dục và Đào tạo sẽ quyết định giải thể trường trong vòng 03 ngày làm việc kể từ ngày quyết định thu hồi thành lập có hiệu lực.


**Gold: 360/2026/NĐ-CP Điều 35 khoản 6 điểm c**

> Giải thể trường dự bị đại học theo quy định tại khoản 1 Điều 33 Nghị định này: Trong thời hạn 03 ngày làm việc kể từ ngày quyết định thu hồi quyết định thành lập trường dự bị đại học có hiệu lực, Bộ trưởng Bộ Giáo dục và Đào tạo quyết định giải thể trường dự bị đại học.

---
## q703 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Nếu không đồng ý với quyết định giải quyết của cơ quan điều tra, người khiếu nại có thể làm gì tiếp theo?

*Đáp án nháp của mô hình:* Người khiếu nại có quyền khiếu nại đến Viện trưởng Viện kiểm sát cùng cấp trong vòng 03 ngày kể từ ngày nhận được quyết định giải quyết khiếu nại.


**Gold: 101/2015/QH13 Điều 475 khoản 1**

> Nếu không đồng ý với quyết định giải quyết của Thủ trưởng Cơ quan điều tra thì trong thời hạn 03 ngày kể từ ngày nhận được quyết định giải quyết khiếu nại, người khiếu nại có quyền khiếu nại đến Viện trưởng Viện kiểm sát cùng cấp. Trong thời hạn 07 ngày kể từ ngày nhận được khiếu nại, Viện trưởng Viện kiểm sát cùng cấp phải xem xét, giải quyết.

---
## q704 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Trong tố tụng hình sự, Viện trưởng Viện kiểm sát cấp trên trực tiếp phải giải quyết khiếu nại trong thời hạn bao lâu kể từ khi nhận được?

*Đáp án nháp của mô hình:* Trong vòng 7 ngày kể từ ngày nhận được khiếu nại


**Gold: 101/2015/QH13 Điều 474 khoản 2**

> Trong thời hạn 07 ngày kể từ ngày nhận được khiếu nại, Viện trưởng Viện kiểm sát cấp trên trực tiếp, Viện trưởng Viện kiểm sát nhân dân tối cao phải xem xét, giải quyết.

---
## q705 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Thời hạn giải quyết hồ sơ xác định nghĩa vụ tài chính điện tử bắt đầu từ ngày nào?

*Đáp án nháp của mô hình:* Từ ngày ghi trên Thông báo chấp nhận hồ sơ xác định nghĩa vụ tài chính điện tử


**Gold: 19/2021/TT-BTC Điều 36 khoản 2 điểm b**

> Thời hạn giải quyết hồ sơ xác định nghĩa vụ tài chính điện tử được tính từ ngày ghi trên Thông báo chấp nhận hồ sơ xác định nghĩa vụ tài chính điện tử (theo mẫu số 01-2/TB-TĐT ban hành kèm theo Thông tư này).

---
## q706 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Nếu một người đang giữ nhiều chức danh, chức vụ thì tiêu chuẩn sử dụng xe ô tô được áp dụng như thế nào?

*Đáp án nháp của mô hình:* Được áp dụng tiêu chuẩn cao nhất trong số các chức danh, chức vụ đó.


**Gold: 379/2026/NĐ-CP Điều 3 khoản 2**

> Trường hợp một người giữ nhiều chức danh, chức vụ có tiêu chuẩn sử dụng xe ô tô thì được áp dụng tiêu chuẩn cao nhất.

---
## q707 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Khi xem xét bổ nhiệm công chức, cần làm gì để đánh giá năng lực và phù hợp với nhiệm vụ công tác?

*Đáp án nháp của mô hình:* Cần lấy đánh giá từ cơ quan, tổ chức, đơn vị và xem xét hồ sơ nhân sự, đồng thời gặp trực tiếp người được dự kiến bổ nhiệm để trao đổi về yêu cầu nhiệm vụ công tác.


**Gold: 170/2025/NĐ-CP Điều 33 khoản 3**

> Lấy đánh giá, nhận xét của cơ quan, tổ chức, đơn vị và hồ sơ nhân sự theo quy định.
> Gặp nhân sự được dự kiến bổ nhiệm để trao đổi về yêu cầu nhiệm vụ công tác.

---
## q708 · don_vi_dai · trung_lap · TRUNG LẬP

Trạng thái: DỰ PHÒNG
Câu hỏi: Khi tổ chức, cá nhân nộp hồ sơ cấp lại, chuyển đổi giấy chứng nhận khả năng chuyên môn, chứng chỉ chuyên môn tại cơ quan không phải nơi đã cấp thì cơ quan tiếp nhận phải làm gì?

*Đáp án nháp của mô hình:* Cơ quan tiếp nhận hồ sơ phải có văn bản gửi đến cơ quan đã cấp giấy chứng nhận hoặc cơ quan có thẩm quyền cấp giấy chứng nhận để xác minh.


**Gold: 09/2025/TT-BXD Điều 19 khoản 3**

> Trường hợp tổ chức, cá nhân nộp hồ sơ cấp lại, chuyển đổi GCNKNCM, CCCM tại cơ quan không phải là cơ quan cấp GCNKNCM, CCCM, căn cứ vào thẩm quyền quy định tại khoản 1 và khoản 2 Điều này, cơ quan tiếp nhận hồ sơ có văn bản gửi đến cơ quan đã cấp GCNKNCM, CCCM hoặc cơ quan tiếp nhận thẩm quyền cấp GCNKNCM, CCCM để xác minh.

---
