# E4. Giám sát hệ thống giỏi hơn mình

**Câu hỏi của bài.** Khi AI vượt mình ở một việc, việc kiểm tra còn có nghĩa không, và phần nào của khoa học vẫn thuộc về con người?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    1. Viết lập luận **mạnh nhất có thể** cho quan điểm: "Khi AI giỏi hơn, con người nên thôi can thiệp vào nghiên cứu."
    2. Viết ra bằng chứng nào sẽ khiến mình đồng ý với quan điểm đó.
    3. Một người chơi cờ yếu có thể kiểm tra một nước đi của đại kiện tướng bằng những cách nào?

## Phản biện đối với vai trò giám sát của người

Lập luận "phải luôn có người kiểm tra" có một lỗ hổng, và giáo trình này đã nêu bằng chứng cho lỗ hổng đó. Trong phân tích tổng hợp ở bài [B4](../b-tu-chu/04-y-lai.md), khi AI giỏi hơn người, thêm người vào làm kết quả **tệ đi** ([Vaccaro và cộng sự, 2024](https://doi.org/10.1038/s41562-024-02024-1)). Người giám sát kém hơn hệ thống dễ sửa nhầm chỗ đúng thành sai.

Vậy "có người trong vòng lặp" không phải là câu trả lời. Câu hỏi đúng là: **người làm việc gì trong vòng lặp?**

## Những trường hợp kiểm tra dễ hơn tạo ra

Không cần giỏi ngang hệ thống để kiểm tra nó, nếu bài toán có một trong các tính chất sau:

| Tính chất | Ví dụ | Giới hạn |
|---|---|---|
| **Kết quả có chứng cứ đi kèm** | Nghiệm của phương trình, phản ví dụ, chứng minh trong Lean | Phải phát biểu đúng bài toán |
| **Hậu quả quan sát được** | Dự đoán cấu trúc rồi đo, dự báo rồi chờ | Chậm, có khi đắt |
| **Phân rã được** | Kiểm tra từng bước nhỏ | Bước nào cũng đúng mà tổng thể vẫn có thể sai (bài [B3](../b-tu-chu/03-thuyet-phuc.md)) |
| **Có đối trọng** | Hai hệ thống tranh luận, người làm trọng tài | Phụ thuộc việc hai bên không cùng sai |

Có bằng chứng ban đầu cho hướng này. Người làm việc cùng một trợ lý **không đáng tin** đã vượt cả trợ lý lẫn chính mình khi làm riêng, trong hai bộ câu hỏi thử nghiệm ([Bowman và cộng sự, 2022](https://arxiv.org/abs/2211.03540)). Trọng tài không chuyên phán đoán tốt hơn khi được nghe hai bên tranh luận ([Khan và cộng sự, 2024](https://arxiv.org/abs/2402.06782)). Đây là các thiết lập nhỏ, có đáp án biết trước. Chưa rõ kết quả có giữ được với những câu hỏi mở của nghiên cứu thật không.

Người chơi cờ yếu ở câu dự đoán số 3 có thể: xem ván cờ kết thúc thế nào, nhờ máy khác tìm nước phản đòn, yêu cầu đại kiện tướng chỉ ra biến chính rồi thử từng nhánh. Họ **không** thể đánh giá bằng cảm nhận xem nước đi có hay không.

## Phần không kiểm tra hộ được

Có những phần mà "giỏi hơn" không có nghĩa rõ ràng, nên AI giỏi lên không tự giải quyết được:

1. **Câu hỏi có đúng là câu cần hỏi không.** Khoảng cách giữa 31,5% đúng kỹ thuật và 6,5% đúng ý định ở bài [E2](02-kiem-chung-dau-ra.md) nằm ở đây. Ý định thuộc về người hỏi.
2. **Đánh đổi nào chấp nhận được.** Rủi ro cho ai, lợi ích cho ai, sai số bao nhiêu là đủ. Đây là lựa chọn giá trị, cần người chịu trách nhiệm.
3. **Hiểu biết của con người.** Nếu mục đích của khoa học chỉ là dự đoán thì một hộp đen tốt là đủ. Nếu mục đích gồm cả việc con người **hiểu** thế giới thì phần hiểu không giao đi được, giống như không thể nhờ người khác tập thể dục hộ.
4. **Đa dạng.** Một cộng đồng mà ai cũng hỏi cùng vài hệ thống có thể hẹp lại, kể cả khi từng câu trả lời đều tốt (bài [B3](../b-tu-chu/03-thuyet-phuc.md)).

Điểm 3 là một quan điểm về giá trị, không phải kết luận khoa học. Có người không đồng ý, và nên thảo luận.

## Điều chưa ai biết

- Kỹ năng nào của người còn cần sau năm hay mười năm. Mọi danh sách, gồm cả danh sách ngầm trong giáo trình này, là phỏng đoán.
- Mai một kỹ năng ở người đã thạo xảy ra nhanh đến đâu (bằng chứng trái chiều ở bài B4).
- Các phương pháp giám sát có còn hoạt động khi khoảng cách năng lực lớn hơn nhiều so với trong thí nghiệm không.
- Việc theo dõi chuỗi suy luận của mô hình có đáng tin lâu dài không. Một nhóm lớn các nhà nghiên cứu gọi đây là cơ hội **mong manh** ([Korbak và cộng sự, 2025](https://arxiv.org/abs/2507.11473)).

Trong tình trạng không chắc đó, có một lập luận theo kiểu ra quyết định: giữ năng lực tự suy nghĩ thì tốn một ít thời gian. Đánh mất nó rồi mới biết là cần thì lấy lại rất chậm. Chi phí hai phía không đối xứng, nên nghiêng về phía giữ. Lập luận này yếu đi nếu chi phí giữ tăng cao, và mỗi người nên tự tính lại định kỳ.

## Bản cam kết cá nhân

Kết thúc giáo trình bằng một trang tự viết. Đây là khung gợi ý, không phải nội dung để chép:

```text
1. Câu hỏi nghiên cứu của mình do mình chọn, vì lý do: ...
2. Mình không ký tên dưới điều gì mà mình không ... được.
3. Việc mình giao hẳn cho AI: ...
4. Việc mình luôn tự làm trước: ...
5. Cách mình biết mình đang bị dẫn dắt: ...
6. Mình sẽ khai báo việc dùng AI bằng cách: ...
7. Điều sẽ khiến mình sửa bản này: ...
Ngày viết:              Ngày xem lại:
```

Dòng 7 làm cho bản cam kết trở thành một tuyên bố có thể sai, theo đúng tinh thần của bài [A2](../a-nen-tang/02-tuyen-bo-bang-chung.md).

## Hiểu sai thường gặp

- **"AI vượt trội thì học làm gì nữa."** Câu này giả định mục đích duy nhất của việc học là cạnh tranh năng suất với máy.
- **"Con người luôn có điều gì đó máy không làm được."** Chưa có cơ sở để khẳng định. Giáo trình này không dựa vào giả định đó.
- **"Giám sát là đọc lại đầu ra."** Giám sát là thiết kế để sai lầm **lộ ra được**.

## Việc mang về

Viết bản cam kết trong 30 phút, bằng tay, không dùng AI. Đặt lịch xem lại sau ba tháng.

## Bài tập

1. **(Dễ)** Với mỗi việc sau, chỉ ra tính chất nào ở bảng trên giúp người không chuyên kiểm tra được: phân tích số nguyên ra thừa số, dự báo thời tiết ngày mai, tóm tắt một cuốn sách, đề xuất hướng nghiên cứu.
2. **(Trung bình)** Quay lại lập luận đã viết ở phần khởi động, câu 1. Viết lời đáp mạnh nhất. Sau đó cho biết hiện mình tin bên nào, bao nhiêu phần trăm, và dữ kiện nào nặng nhất.
3. **(Khó)** Thiết kế một thí nghiệm nhỏ kiểm tra xem mình có giám sát được AI ở một việc mà AI giỏi hơn mình không. Nêu cách biết đáp án đúng, mức cơ sở, và kết quả nào sẽ khiến mình ngừng can thiệp vào loại việc đó.

[Lời giải phần E](../loi-giai/e.md)
