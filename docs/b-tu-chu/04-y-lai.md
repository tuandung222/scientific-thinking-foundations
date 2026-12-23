# B4. Ỷ lại và mai một kỹ năng

**Câu hỏi của bài.** Kỹ năng nào mất đi khi giao việc cho máy, và mất theo cơ chế nào?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Một công cụ đúng 99%. Người giám sát xem 200 kết quả mỗi ngày. Trung bình một ngày gặp mấy lỗi? Người đó còn bắt được lỗi không?
    2. Khi kết hợp người với AI, kết quả trung bình tốt hơn hay kém hơn **bên giỏi hơn** trong hai bên?

## Thiên lệch tự động hóa

Hiện tượng ỷ lại vào máy được nghiên cứu từ lâu trong hàng không và y tế. Người dùng mắc hai loại lỗi: **bỏ sót** (máy không báo nên không để ý) và **làm theo** (máy báo sai vẫn làm). Một bài tổng quan kết luận thiên lệch này có ở cả người mới lẫn chuyên gia, và không ngăn được chỉ bằng huấn luyện hay lời dặn ([Parasuraman và Manzey, 2010](https://doi.org/10.1177/0018720810376055)). Một tổng quan khác, tập trung vào y tế, lạc quan hơn: nó ghi nhận vài yếu tố làm giảm nhẹ, gồm huấn luyện, nhấn mạnh trách nhiệm cá nhân, và đưa **thông tin** thay cho khuyến nghị ([Goddard và cộng sự, 2012](https://doi.org/10.1136/amiajnl-2011-000089)). Giảm nhẹ được, nhưng không nên trông chờ xóa bỏ được.

Cơ chế liên quan đến chú ý. Khi máy hầu như luôn đúng, sự kiện "máy sai" trở nên hiếm, và con người canh chừng sự kiện hiếm rất kém. Trong câu dự đoán số 1, trung bình có hai lỗi mỗi ngày, lẫn trong 198 kết quả đúng.

## Hiệu quả của tổ hợp người và AI

Tổng hợp 106 thí nghiệm với 370 hiệu ứng: trung bình, tổ hợp người và AI **kém hơn** bên giỏi nhất khi làm một mình ($g=-0{,}23$, khoảng tin cậy 95% từ $-0{,}39$ đến $-0{,}07$). Phần thua nằm ở việc ra quyết định. Ở việc tạo nội dung thì có lợi hơn. Khi người giỏi hơn AI, kết hợp giúp ích. Khi **AI giỏi hơn người**, kết hợp làm kết quả tệ đi ([Vaccaro và cộng sự, 2024](https://doi.org/10.1038/s41562-024-02024-1)). Các thí nghiệm này được công bố từ 2020 đến giữa 2023.

Kết quả này không ủng hộ câu nói quen thuộc "cứ có người ở trong vòng lặp là an toàn". Người chỉ có ích khi họ biết **lúc nào** nên cãi lại máy. Đó là một kỹ năng, và nó chính là thứ có thể mai một.

## Bằng chứng trái chiều về mai một

| | [Budzyń và cộng sự, 2025](https://doi.org/10.1016/S2468-1253(25)00133-5) | [Pedersen và cộng sự, 2026](https://doi.org/10.1055/a-2858-7084) |
|---|---|---|
| Bối cảnh | 19 bác sĩ nội soi giàu kinh nghiệm, Ba Lan | 13 bác sĩ (7 ít, 6 nhiều kinh nghiệm), Na Uy |
| Thiết kế | Quan sát, so ba tháng trước và sau khi có AI | Tiến cứu, ba giai đoạn: trước, trong, sau khi gỡ AI |
| Đo | Tỉ lệ phát hiện u tuyến ở ca **không** dùng AI | Tỉ lệ phát hiện polyp từ 5 mm |
| Kết quả | Giảm từ 28,4% xuống 22,4% | Không thấy mai một, cũng không thấy lên tay; khoảng tin cậy còn rộng (nhóm ít kinh nghiệm: OR 1,03, từ 0,79 đến 1,34) |

*Số liệu của Budzyń lấy từ một bản tóm tắt của hội chuyên khoa, chưa đối chiếu với toàn văn. Số liệu của Pedersen lấy từ tóm tắt đã đăng ký.*

Nghiên cứu thứ nhất được báo chí nhắc nhiều. Nghiên cứu thứ hai ít được nhắc. Một người đọc cẩn thận dừng ở câu: **khả năng mai một là có thật về cơ chế, bằng chứng trực tiếp ở chuyên gia còn ít và chưa thống nhất.** Với người **đang học**, bằng chứng mạnh hơn vì có thử nghiệm ngẫu nhiên (bài [A1](../a-nen-tang/01-hoc-lai-tu-duy.md)).

## Ba tầng của sự phụ thuộc

Không phải phụ thuộc nào cũng xấu. Không ai tự khai căn bằng tay để giữ năng lực.

1. **Phụ thuộc công cụ.** Việc cơ học, kết quả kiểm tra được dễ dàng. Chấp nhận được. Ví dụ: định dạng bảng, chuyển đổi cú pháp.
2. **Phụ thuộc kỹ năng.** Mất khả năng tự làm **và** tự kiểm tra. Cần cân nhắc: kỹ năng này có cần để giám sát công cụ không? Ví dụ: gỡ lỗi, đọc chứng minh, chọn kiểm định.
3. **Phụ thuộc phán đoán.** Không còn tự quyết định điều gì đáng làm và điều gì đáng tin nếu chưa hỏi. Đây là tầng cần tránh nhất.

Phép thử để xếp tầng: **nếu công cụ sai, mình có nhận ra không?** Nếu có, đó là tầng 1. Nếu không và hậu quả đáng kể, đó là tầng 2 trở lên.

## Những can thiệp có bằng chứng

- **Buộc suy nghĩ trước.** Ba cách thiết kế buộc người dùng tự cân nhắc trước khi thấy hoặc nhận lời khuyên của AI làm giảm rõ sự ỷ lại so với chỉ kèm lời giải thích, trong một thí nghiệm 199 người. Đổi lại, người dùng **ít thích** những thiết kế hiệu quả nhất, và người vốn ưa suy nghĩ được lợi nhiều hơn ([Buçinca và cộng sự, 2021](https://arxiv.org/abs/2102.09692)).
- **Lời giải thích kèm theo không đủ.** Cùng nghiên cứu ghi nhận rằng thêm lời giải thích của AI không tự nó làm giảm ỷ lại.
- **Rào chắn sư phạm.** Trong thử nghiệm của Bastani, bản chỉ gợi ý thay vì đưa đáp án đã giảm phần lớn tác hại đến việc học.

Điểm chung: phần khó được giữ lại cho người. Khó chịu không có nghĩa là cách làm sai, và thoải mái cũng không có nghĩa là cách làm đúng. Vì thế không thể dùng mức thoải mái để chọn cách dùng AI.

## Hiểu sai thường gặp

- **"Mình vẫn kiểm tra đầu ra nên không ỷ lại."** Kiểm tra bao nhiêu phần, và lần cuối bắt được lỗi là khi nào? Không có con số thì chưa biết.
- **"Kỹ năng cũ mất thì học kỹ năng mới."** Đúng với tầng 1. Với tầng 2, kỹ năng cũ có thể chính là thứ cần để kiểm tra công cụ.
- **"Nghiên cứu nội soi chứng minh AI làm bác sĩ kém đi."** Một nghiên cứu quan sát không chứng minh, và một thử nghiệm sau đó không thấy.

## Việc mang về

Liệt kê mọi việc đã giao cho AI trong bảy ngày qua. Xếp từng việc vào ba tầng. Với việc ở tầng 2, ghi một buổi mỗi tháng tự làm không có AI.

## Bài tập

1. **(Dễ)** Phân tầng: nhờ AI viết biểu thức chính quy; nhờ AI chọn đề tài; nhờ AI chọn kiểm định thống kê; nhờ AI sửa ngữ pháp tiếng Anh.
2. **(Trung bình)** AI sai 5%. Người soát 20% số kết quả và bắt được 70% lỗi trong phần đã soát. Tỉ lệ lỗi còn lọt là bao nhiêu? Tăng tỉ lệ soát lên 40% hay tăng khả năng bắt lỗi lên 100% thì lợi hơn?
3. **(Khó)** Hai nghiên cứu nội soi khác nhau ở những điểm nào có thể giải thích kết quả trái chiều? Thiết kế một nghiên cứu phân xử được, nêu biến đo chính và cách chọn mẫu.

[Lời giải phần B](../loi-giai/b.md)
