# C2. Đọc tài liệu và kiểm tra trích dẫn

**Câu hỏi của bài.** Đọc thế nào để biết một bài báo đã chứng minh điều gì, và làm sao tin được một danh mục tham khảo?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Trong danh mục tham khảo gần nhất mình viết, bao nhiêu phần trăm số bài đã được mở ra đọc?
    2. Bao nhiêu phần trăm bài được nhận ở NeurIPS 2025 có ít nhất một trích dẫn không tồn tại?
    3. Một DOI mở được trang bài báo. Điều đó xác nhận được những gì?

## Đọc ba lượt

[Keshav (2007)](https://doi.org/10.1145/1273445.1273458) đề xuất cách đọc ba lượt, mỗi lượt có mục tiêu riêng. Bản điều chỉnh cho giáo trình này:

| Lượt | Thời gian | Đọc gì | Đầu ra bắt buộc |
|---|---|---|---|
| 1. Định vị | 5 đến 10 phút | Tên, tóm tắt, tiêu đề mục, hình, kết luận | Một câu: bài tuyên bố điều gì? Đọc tiếp hay dừng? |
| 2. Bằng chứng | Khoảng 1 giờ | Hình, bảng, thiết lập thí nghiệm | Bảng "tuyên bố, bằng chứng, loại tuyên bố" (bài [A2](../a-nen-tang/02-tuyen-bo-bang-chung.md)) |
| 3. Tái tạo | 4 giờ trở lên | Toàn bộ, kèm phụ lục | Tự dựng lại lập luận hoặc thí nghiệm chính từ trí nhớ |

Đa số bài chỉ cần lượt 1. Vài bài nền tảng cần lượt 3. Sai lầm phổ biến là đọc mọi bài ở mức lưng chừng: quá lâu để định vị, quá nông để hiểu.

**Thứ tự đọc khuyên dùng ở lượt 2:** xem bảng kết quả **trước** khi đọc lời tác giả bình luận về bảng đó. Tự viết kết luận của mình rồi so sánh.

## Câu hỏi cho lượt 2

1. Baseline có được tinh chỉnh công bằng không?
2. Khoảng dao động là của cái gì: seed, tập test, hay người chấm?
3. Kết quả nào **vắng mặt** mà lẽ ra phải có?
4. Tuyên bố trong tóm tắt có rộng hơn thí nghiệm không?
5. Ai được lợi nếu kết quả này đúng?

## Trích dẫn không tồn tại và trích dẫn sai

Vấn đề này đã đo được:

- Trong các bài tổng quan ngắn do ChatGPT viết năm 2023, 55% trích dẫn của GPT-3.5 và 18% của GPT-4 là không có thật. Trong số trích dẫn **có thật**, lần lượt 43% và 24% vẫn có lỗi đáng kể ([Walters và Wilder, 2023](https://doi.org/10.1038/s41598-023-41032-5)).
- Một phân tích 100 trích dẫn ảo do AI sinh ra tìm thấy trong 53 bài được nhận ở NeurIPS 2025, khoảng 1% số bài, dù mỗi bài có 3 đến 5 người bình duyệt ([Ansari, 2026](https://arxiv.org/abs/2602.05930)).
- Một nghiên cứu khác dùng định nghĩa và công cụ khác, ước lượng rằng năm 2025 khoảng 1 trong 20 bài ở NeurIPS và USENIX Security có ít nhất hai trích dẫn nhiều khả năng là ảo ([Russinovich và cộng sự, 2026](https://arxiv.org/abs/2607.00738)).

Hai con số cuối chênh nhau vì cách tìm khác nhau. Con số đầu chỉ tính các bài chứa 100 trích dẫn ảo đã được tìm thấy, nên là cận dưới. Con số sau là ước lượng từ việc quét tự động các bài được nhận. Cả hai chưa kể lỗi khó thấy hơn: bài có thật nhưng **không nói điều được gán cho nó**.

Lỗi này có trước AI. Một mô hình thống kê dựa trên cách các lỗi in lặp lại trong danh mục tham khảo ước lượng chỉ khoảng 20% người trích dẫn đã đọc bản gốc ([Simkin và Roychowdhury, 2003](https://arxiv.org/abs/cond-mat/0212043)).

## Ba tầng kiểm tra một trích dẫn

| Tầng | Câu hỏi | Ai làm được |
|---|---|---|
| 1. Tồn tại | Mã DOI hoặc arXiv có tồn tại không? | Máy |
| 2. Đúng bài | Mã đó có dẫn tới đúng tên bài, đúng tác giả không? | Máy so tên bài, người đối chiếu tác giả và năm |
| 3. Đúng nội dung | Bài có nói điều được gán cho nó, với cùng điều kiện và mức mạnh không? | Người, phải mở bài ra |

Tầng 1 và 2 dùng công cụ kèm theo repo:

```bash
uv run python -m scithink.references docs/phu-luc/tai-lieu.md
```

Công cụ đọc các hàng bảng Markdown có DOI hoặc mã arXiv, tra tên đã đăng ký ở Crossref và arXiv, báo mã sai và liệt kê các thông báo sau xuất bản như đính chính hay thông báo quan ngại. Công cụ không so tác giả và năm. Câu trả lời cho dự đoán số 3: một DOI mở được chỉ xác nhận tầng 1.

Tầng 3 không có đường tắt. Quy tắc tối thiểu: **mọi bài được trích dẫn để nâng đỡ một tuyên bố chính phải được mở ra, và câu nâng đỡ phải tìm thấy được trong đó.** Ghi số trang hoặc số bảng vào ghi chú.

## Mức đã đọc

Trong danh mục của repo này, mỗi nguồn được ghi một trong năm mức: **toàn văn**, **một phần**, **tóm tắt**, **thứ cấp** và **chưa mở**. Xem [phụ lục tài liệu](../phu-luc/tai-lieu.md). Nên làm tương tự trong ghi chú riêng. Khi viết bài, không để một tuyên bố chính dựa trên nguồn chỉ mới đọc tóm tắt. Giáo trình này chưa đạt chuẩn đó ở nhiều chỗ, nên hãy mở bài gốc trước khi trích lại.

## Bản đồ tài liệu

Sau khoảng mười bài, dựng một bảng mà mỗi hàng là một **tuyên bố**, không phải một bài báo:

| Tuyên bố | Ủng hộ | Chống hoặc không thấy | Khác nhau ở đâu | Còn thiếu |
|---|---|---|---|---|
| Dùng AI làm chuyên gia mai một kỹ năng | Budzyń 2025 | Pedersen 2026 | Thiết kế, biến đo, đối tượng nghiên cứu | Thử nghiệm ngẫu nhiên |

Bảng theo bài báo cho ra một danh sách tóm tắt. Bảng theo tuyên bố cho ra khoảng trống.

## Khi có AI tham gia

- **Tốt:** tìm từ khóa của lĩnh vực khác cho cùng một ý; giải thích một ký hiệu; gợi ý bài cần đọc, với điều kiện kiểm tra tầng 1 và 2 ngay.
- **Rủi ro:** tóm tắt thay cho lượt 2. Bản tóm tắt thường giữ kết luận và bỏ điều kiện.
- **Kỷ luật:** tự viết bảng tuyên bố trước, rồi hỏi AI "mình bỏ sót điều gì ở bài này?" và đối chiếu với bài gốc.

## Hiểu sai thường gặp

- **"Bài đăng ở nơi uy tín thì khỏi kiểm tra."** Xem các con số ở trên.
- **"Trích dẫn nhiều là đúng."** Bài [B3](../b-tu-chu/03-thuyet-phuc.md) có ví dụ uy tín được dựng chỉ bằng trích dẫn.
- **"Bài đã công bố thì cố định."** Ba nguồn quan trọng trong giáo trình này có thông báo sau xuất bản trong hai năm 2025 và 2026.

## Việc mang về

Lấy danh mục tham khảo của bài viết gần nhất. Chép danh mục thành bảng Markdown rồi chạy công cụ kiểm tra. Sau đó chọn ngẫu nhiên năm mục và làm tầng 3 bằng tay. Ghi tỉ lệ lỗi.

## Bài tập

1. **(Dễ)** Đọc lượt 1 ba bài báo trong 30 phút. Viết một câu tuyên bố cho mỗi bài.
2. **(Trung bình)** Làm [hồ sơ 5](../thuc-hanh/index.md) về danh mục có lỗi.
3. **(Khó)** Chọn một con số hay được nhắc trong lĩnh vực của mình. Lần ngược chuỗi trích dẫn tới nguồn đầu tiên có dữ liệu. Vẽ chuỗi và đánh dấu chỗ con số bị đổi nghĩa.

[Lời giải phần C](../loi-giai/c.md)
