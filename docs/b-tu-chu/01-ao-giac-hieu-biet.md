# B1. Ảo giác hiểu biết

**Câu hỏi của bài.** Làm sao phân biệt "đọc thấy hiểu" với "hiểu"?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    1. Chấm từ 1 đến 7: mình hiểu cách khóa kéo hoạt động đến mức nào?
    2. Vẽ và viết ra từng bước vì sao kéo con trượt lên thì hai hàng răng khớp vào nhau.
    3. Chấm lại câu 1.
    4. Làm lại cả ba bước với một khái niệm trong lĩnh vực của mình, ví dụ "vì sao residual connection giúp huấn luyện mạng sâu".

## Khoảng cách giữa cảm giác và năng lực giải thích

Bài khởi động ở trên phỏng theo thí nghiệm của [Rozenblit và Keil (2002)](https://doi.org/10.1207/s15516709cog2605_1). Người tham gia tự chấm mức hiểu, viết lời giải thích chi tiết, rồi chấm lại. Kết quả chung: người ta tưởng mình hiểu các hiện tượng phức tạp chính xác và sâu hơn nhiều so với thực tế. Ảo giác này mạnh nhất ở **kiến thức giải thích**, yếu hơn ở dữ kiện, quy trình và cốt truyện.

Nghiên cứu khoa học gần như toàn bộ là kiến thức giải thích.

Một bằng chứng cùng hướng đến từ nghiên cứu về trí nhớ. Đọc lại nhiều lần làm người học **tự tin hơn** về khả năng nhớ, nhưng sau hai ngày và sau một tuần, nhóm tự kiểm tra nhớ tốt hơn hẳn nhóm đọc lại ([Roediger và Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)). Sự trôi chảy lúc đọc là tín hiệu sai.

## AI làm ảo giác này mạnh thêm bằng cách nào

[Messeri và Crockett (2024)](https://doi.org/10.1038/s41586-024-07146-0) lập luận rằng các giải pháp AI trong khoa học có thể khai thác những giới hạn nhận thức của con người: người dùng tin rằng mình hiểu nhiều hơn thực tế, trong khi cộng đồng dần dồn về những câu hỏi và phương pháp hợp với AI. Đây là một bài lập luận lý thuyết, không phải thí nghiệm. Ba cơ chế đáng tự quan sát:

1. **Lời giải thích có sẵn theo yêu cầu.** Lúc nào cũng hỏi lại được nên não coi như đã biết.
2. **Văn bản mượt.** Mọi bước nối nhau êm nên không có chỗ vấp để nhận ra mình chưa hiểu.
3. **Độ rộng giả.** Đọc mười bản tóm tắt cho cảm giác nắm cả lĩnh vực, trong khi chưa chạm vào một phép đo nào.

Ở tầm cộng đồng, một phân tích trên 41,3 triệu bài báo thấy nhà khoa học dùng công cụ AI công bố nhiều hơn khoảng 3 lần và được trích dẫn nhiều hơn khoảng 4,8 lần, còn phạm vi chủ đề của cả tập thể co lại khoảng 4,6% ([Hao và cộng sự, 2026](https://doi.org/10.1038/s41586-025-09922-y)). Đây là dữ liệu quan sát. Người giỏi và nhiều nguồn lực có thể vừa dùng AI vừa công bố nhiều, nên hai con số đầu không đo tác dụng của AI.

## Năm phép thử cho sự hiểu

Từ dễ đến khó. Mỗi phép thử làm khi **đã đóng tài liệu và đóng AI**.

| Phép thử | Câu lệnh cho chính mình | Hỏng ở đây nghĩa là |
|---|---|---|
| Kể lại | Nói lại lập luận trong ba phút | Chưa có khung |
| Tái tạo | Viết lại công thức hoặc code từ yêu cầu ban đầu | Mới nhớ mặt chữ |
| Dự đoán | Nếu đổi tham số này thì kết quả đi về đâu? | Chưa có mô hình nhân quả |
| Phá vỡ | Khi nào phương pháp này thất bại? | Chưa biết giới hạn |
| Chuyển giao | Áp dụng vào một bài toán bề ngoài khác hẳn | Hiểu gắn với ví dụ |

Tự tạo ra nội dung cũng giúp nhớ tốt hơn đọc nội dung có sẵn. Hiện tượng này có tên là hiệu ứng tự tạo ([Slamecka và Graf, 1978](https://doi.org/10.1037/0278-7393.4.6.592)). Trong bài tổng quan về mười kỹ thuật học, tự kiểm tra và học rải theo thời gian được xếp hạng hữu ích cao ([Dunlosky và cộng sự, 2013](https://doi.org/10.1177/1529100612453266)).

## Dùng AI để lộ chỗ chưa hiểu

Đổi vai: người giải thích, AI đặt câu hỏi.

```text
Mình sẽ giải thích <khái niệm> bằng lời của mình. Hãy đóng vai người chất vấn.
- Mỗi lượt chỉ hỏi một câu, nhắm vào bước lập luận yếu nhất.
- Không đưa đáp án, không khen.
- Nếu mình sai, chỉ nói "bước này chưa đứng vững" và hỏi tiếp.
- Sau 6 câu, liệt kê những chỗ mình còn mơ hồ.
Lời giải thích của mình: ...
```

Cách này giữ phần khó (tạo ra lời giải thích) ở phía người học. Lưu ý rằng AI có thể chất vấn sai, nên khi bất đồng thì quay về nguồn gốc hoặc chạy thử.

## Hiểu sai thường gặp

- **"Hỏi AI đến khi hết thắc mắc là đã hiểu."** Hết thắc mắc là cảm giác. Đóng máy và làm phép thử tái tạo.
- **"Ghi chú đầy đủ là hiểu."** Ghi chú do AI viết là hiểu biết đang nằm ngoài đầu mình.
- **"Không hiểu là do kém."** [Schwartz (2008)](https://doi.org/10.1242/jcs.033340) cho rằng cảm giác ngu ngơ là trạng thái bình thường của người làm nghiên cứu, vì họ đang đứng ở chỗ chưa ai biết. Lấp cảm giác đó bằng câu trả lời tức thì sẽ mất cơ hội nhận ra câu hỏi thật.

## Việc mang về

Chọn một khái niệm mình đã đọc qua AI trong tháng này. Làm phép thử tái tạo trong 20 phút. Ghi vào sổ: tái tạo được bao nhiêu phần, vấp ở bước nào.

## Bài tập

1. **(Dễ)** Xếp ba hoạt động theo mức nguy cơ tạo ảo giác hiểu biết và giải thích: đọc tóm tắt do AI viết, tự chứng minh rồi nhờ AI soi, xem AI chứng minh từng bước.
2. **(Trung bình)** Thiết kế một thí nghiệm nhỏ trên chính mình để đo khoảng cách giữa mức hiểu tự chấm và điểm tái tạo, với 10 khái niệm. Chỉ rõ đo gì trước, đo gì sau.
3. **(Khó)** Dùng dữ liệu của Hao và cộng sự, nêu hai cơ chế khác nhau có thể tạo ra cả hai hiện tượng "cá nhân công bố nhiều hơn" và "tập thể hẹp lại". Dữ liệu nào phân biệt được hai cơ chế?

[Lời giải phần B](../loi-giai/b.md)
