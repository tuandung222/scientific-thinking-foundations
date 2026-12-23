# A1. Học tư duy khoa học khi có AI

**Câu hỏi của bài.** Khi AI làm được ngày càng nhiều phần việc nghiên cứu, người học còn cần rèn điều gì, và có bằng chứng nào cho câu trả lời đó?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Viết ra ba việc trong nghiên cứu mà hiện nay phải nhờ AI mới làm được. Với mỗi việc, một năm trước có tự làm được không?
    2. Đoán: trong một thử nghiệm ngẫu nhiên năm 2025, lập trình viên giàu kinh nghiệm làm việc nhanh hơn hay chậm hơn khi được dùng AI? Bao nhiêu phần trăm? Ghi kèm khoảng mà mình tin 80% là chứa con số thật.
    3. Khoa học cần gì ở một người, ngoài việc tạo ra câu trả lời đúng?

## Hai đại lượng dễ bị nhập làm một

**Kết quả khi có công cụ** là chất lượng công việc lúc đang dùng AI. **Năng lực** là điều còn lại khi không có công cụ, hoặc khi công cụ sai. Nghiên cứu về học tập đã phân biệt hai đại lượng này từ lâu: kết quả trong lúc luyện là chỉ báo kém cho việc học lâu dài, và một cách luyện có thể nâng cái này trong khi hạ cái kia ([Soderstrom và Bjork, 2015](https://doi.org/10.1177/1745691615569000)).

AI tạo sinh thường nâng đại lượng thứ nhất, dù không phải ở mọi việc. Câu hỏi khó là điều gì xảy ra với đại lượng thứ hai.

## Bằng chứng hiện có

| Nghiên cứu | Thiết kế | Kết quả chính | Giới hạn cần nhớ |
|---|---|---|---|
| [Bastani và cộng sự, 2025](https://doi.org/10.1073/pnas.2422633122) | Thử nghiệm thực địa, gần một nghìn học sinh phổ thông học toán | Lúc luyện tập có GPT-4: điểm tăng 48%. Khi rút công cụ: thấp hơn nhóm chưa từng dùng 17%. Bản có rào chắn sư phạm giảm phần lớn tác hại | Một môn, một độ tuổi, GPT-4 |
| [Shen và Tamkin, 2026](https://arxiv.org/abs/2601.20245) | Thử nghiệm ngẫu nhiên, 52 lập trình viên học một thư viện lạ | Điểm kiểm tra của nhóm dùng AI thấp hơn 15,4% thang điểm. Không thấy khác biệt có ý nghĩa về thời gian | Mẫu nhỏ, chỉ đo ngay sau khi học, do công ty AI thực hiện, bản v3 có sửa số liệu |
| [Becker và cộng sự, 2025](https://arxiv.org/abs/2507.09089) | Thử nghiệm ngẫu nhiên, 16 lập trình viên, 246 việc | Trước khi làm, họ dự đoán nhanh hơn 24%. Sau khi làm, họ tin là nhanh hơn 20%. Đo được: **chậm hơn 19%** | Công cụ đầu 2025, 16 người |
| [Lee và cộng sự, 2025](https://doi.org/10.1145/3706598.3713778) | Khảo sát 319 người làm việc trí óc | Tin AI nhiều hơn đi kèm ít tư duy phản biện hơn. Tin vào bản thân nhiều hơn đi kèm nhiều tư duy phản biện hơn | Tự báo cáo, tương quan |
| [Kosmyna và cộng sự, 2025](https://arxiv.org/abs/2506.08872) | Viết luận kèm đo điện não, 54 người, buổi cuối còn 18 | Nhóm dùng mô hình ngôn ngữ có kết nối não yếu nhất trong lúc viết, khó trích lại bài của chính mình | Bản thảo chưa qua bình duyệt, mẫu buổi cuối rất nhỏ. Kết nối yếu lúc viết **không** chứng minh tổn hại lâu dài |

Hàng thứ ba chứa hai bài học tách rời. Bài học thứ nhất là con số 19%, và con số này gắn với thời điểm: tháng 2 năm 2026, chính nhóm tác giả thông báo rằng lập trình viên có lẽ đã được AI giúp nhanh hơn so với đầu 2025, nhưng thí nghiệm mới bị lệch vì nhiều người không chịu làm việc thiếu AI ([METR, 2026](https://metr.org/blog/2026-02-24-uplift-update/)). Bài học thứ hai bền hơn: **người trong cuộc tự ước lượng sai cả dấu lẫn độ lớn**, kể cả ngay sau khi làm xong. Cảm giác năng suất không thay được phép đo.

## Mức độ vượt trội của AI

Câu "AI đã giỏi hơn con người" cần được tách theo việc. Vài mốc có thể kiểm tra:

- Một hệ thống tự động viết trọn một bài báo, và bài đó qua vòng bình duyệt đầu của một workshop thuộc hội nghị học máy lớn. Workshop có tỉ lệ nhận 70% ([Lu và cộng sự, 2026](https://doi.org/10.1038/s41586-026-10265-5)).
- Một hệ thống khác được cho chạy trên 700 bài toán Erdős còn mở. Trong 200 lời giải mà chuyên gia phân định được đúng sai, 31,5% đúng về kỹ thuật và **6,5% đúng với ý định của câu hỏi** ([Feng và cộng sự, 2026](https://arxiv.org/abs/2602.10177)). Con số nhỏ này gồm cả lời giải mới cho bài toán chưa ai giải.
- Trong một thử nghiệm với 758 nhà tư vấn, người dùng AI làm nhiều việc hơn 12,2% và nhanh hơn 25,1% ở các việc nằm trong khả năng của AI. Ở một việc nằm ngoài, họ có xác suất trả lời đúng **thấp hơn** 19% ([Dell'Acqua và cộng sự, 2026](https://doi.org/10.1287/orsc.2025.21838)).

Các mốc này cũ đi rất nhanh, và chiều hướng là đi lên. Điều nên rút ra không phải một bảng xếp hạng mà là cấu trúc: năng lực của AI **không đều**, và đường biên giữa chỗ giỏi với chỗ kém không hiện ra trước mắt người dùng.

## Phần việc không mất đi khi AI giỏi lên

Giáo trình này dựa trên ba lập luận. Đây là lập luận, chưa phải kết quả đo, nên cần được đọc với thái độ phản biện.

1. **Bằng chứng không phụ thuộc người nói.** Một kết luận đáng tin vì phép thử đứng sau nó, dù người hay máy viết ra. Đánh giá phép thử là kỹ năng dùng được với mọi nguồn (bài [A2](02-tuyen-bo-bang-chung.md)).
2. **Trách nhiệm không chuyển giao được.** Người ký tên trả lời cho kết quả. Muốn trả lời được thì phải kiểm tra được, và kiểm tra là một kỹ năng cần nuôi (bài [E2](../e-cung-ai/02-kiem-chung-dau-ra.md)).
3. **Chọn câu hỏi là chọn giá trị.** Điều gì đáng biết, đáng đánh đổi và đáng công bố không thể rút ra từ dữ liệu huấn luyện (bài [C1](../c-thiet-ke/01-chon-van-de.md)).

Có một phản biện mạnh với lập luận 2: nếu AI kiểm tra giỏi hơn người thì sao còn cần người? Bài [E4](../e-cung-ai/04-giam-sat.md) trả lời phản biện này một cách nghiêm túc, gồm cả phần chưa ai biết.

## Hiểu sai thường gặp

- **"Vậy nên tránh AI."** Bằng chứng ở trên không nói thế. Trong nghiên cứu của Bastani, bản có rào chắn giữ được phần lớn việc học. Trong nghiên cứu của Shen và Tamkin, ba trong sáu kiểu dùng AI vẫn giữ được kết quả học, và ba kiểu đó đều có người dùng tự suy nghĩ. Cách dùng và cách thiết kế công cụ có ảnh hưởng. Riêng so sánh sáu kiểu dùng là quan sát, không phải chia ngẫu nhiên, nên mới là gợi ý.
- **"AI làm hỏng não."** Chưa có bằng chứng cho câu này. Nghiên cứu điện não hay được viện dẫn đo hoạt động trong lúc viết, không đo tổn thương.
- **"Dùng lâu là tự biết mình đang bị phụ thuộc."** Khoảng cách giữa cảm nhận và số đo ở nghiên cứu của Becker cho thấy cần một phép thử bên ngoài. Bài [E3](../e-cung-ai/03-quy-trinh-ca-nhan.md) hướng dẫn tự làm phép thử đó.

## Việc mang về

Chọn một kỹ năng nghiên cứu mình quan tâm nhất (viết chứng minh, gỡ lỗi, đọc paper, thiết kế thí nghiệm). Trong tuần này làm một việc cỡ hai giờ thuộc kỹ năng đó **không dùng AI**, ghi thời gian và chỗ bí. Đây là mốc ban đầu để so sánh ở tuần 12 của [lộ trình](../thuc-hanh/lo-trinh.md).

## Bài tập

1. **(Dễ)** Trong bảng bằng chứng, chỉ ra nghiên cứu nào cho phép kết luận nhân quả, nghiên cứu nào không, và vì sao.
2. **(Trung bình)** Một bài đăng viết: "Khoa học chứng minh AI làm sinh viên kém đi 17%". Viết lại thành một câu đúng với nghiên cứu gốc, không quá 40 chữ.
3. **(Khó)** Nhóm METR nói việc nhiều lập trình viên từ chối làm việc thiếu AI làm ước lượng bị lệch. Lệch về phía nào, vì sao? Đề xuất một thiết kế ít bị lệch hơn và nêu cái giá phải trả.

[Lời giải phần A](../loi-giai/a.md)
