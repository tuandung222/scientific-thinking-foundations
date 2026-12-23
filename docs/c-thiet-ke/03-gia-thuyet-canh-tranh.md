# C3. Giả thuyết cạnh tranh và thí nghiệm phân biệt

**Câu hỏi của bài.** Trong nhiều thí nghiệm có thể làm, thí nghiệm nào dạy được nhiều nhất?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    Bộ ba số 2, 4, 6 tuân theo một quy luật ẩn. Hãy tìm quy luật bằng cách đưa ra các bộ ba khác. Chơi bằng lệnh:

    ```bash
    uv run python -m scithink.wason 1
    ```

    Ghi lại từng bộ đã thử và lý do thử bộ đó. Chỉ gõ `chot` khi đã chắc chắn.

## Xu hướng tìm điều khớp

Trò chơi trên là thí nghiệm của [Wason (1960)](https://doi.org/10.1080/17470216008416717). Trong 29 người tham gia, chỉ 6 người đi đến đáp án đúng mà không nêu một kết luận sai nào trước đó. Người chơi thường nghĩ ra một quy luật rồi thử những bộ ba **khớp** với nó, nên nhận toàn câu trả lời "đúng" và càng thêm tin.

Xem lại danh sách của mình: có bao nhiêu bộ được chọn vì mình **mong nó sai**? Xu hướng này xuất hiện ở nhiều bối cảnh và được gọi chung là thiên lệch xác nhận ([Nickerson, 1998](https://doi.org/10.1037/1089-2680.2.2.175)).

## Nhiều giả thuyết cùng lúc

Năm 1890, nhà địa chất T. C. Chamberlin khuyên người nghiên cứu giữ song song nhiều giả thuyết làm việc, để không gắn bó tình cảm với một đứa con duy nhất ([in lại năm 1965](https://doi.org/10.1126/science.148.3671.754)). Năm 1964, John Platt gọi phiên bản có kỷ luật của ý này là **suy luận mạnh** ([Platt, 1964](https://doi.org/10.1126/science.146.3642.347)):

1. Nêu các giả thuyết cạnh tranh.
2. Thiết kế thí nghiệm mà mỗi kết quả có thể xảy ra sẽ **loại** ít nhất một giả thuyết.
3. Thực hiện cho sạch.
4. Lặp lại với những gì còn sót.

Câu hỏi để tự nhắc trước mỗi thí nghiệm: *kết quả nào của thí nghiệm này sẽ khiến mình đổi ý?* Không có kết quả nào thì đừng chạy.

## Đo giá trị của một thí nghiệm

Gọi $H$ là giả thuyết đúng (chưa biết) và $R$ là kết quả thí nghiệm. Lượng thông tin kỳ vọng là thông tin tương hỗ

$$I(H;R) = \sum_{h,r} P(h)\,P(r\mid h)\,\log_2\frac{P(r\mid h)}{P(r)}.$$

!!! theorem "Mệnh đề C3.1 (thí nghiệm không phân biệt thì không dạy gì)"
    $I(H;R) = 0$ khi và chỉ khi mọi giả thuyết có xác suất tiên nghiệm dương đều dự đoán cùng một phân phối kết quả.

??? proof "Chứng minh"
    $I(H;R)=\sum_h P(h)\, D_{\mathrm{KL}}\big(P(R\mid h)\,\|\,P(R)\big)$, là tổng các số không âm. Tổng bằng 0 khi và chỉ khi $P(R\mid h) = P(R)$ với mọi $h$ có $P(h)>0$, tức mọi giả thuyết cho cùng phân phối. Chiều ngược lại hiển nhiên.

```python
from scithink.belief import expected_information

prior = [1 / 3, 1 / 3, 1 / 3]
# Thí nghiệm 1: cả ba giả thuyết đều dự đoán loss giảm
print(expected_information(prior, [[0.95, 0.05]] * 3))  # 0.0 bit
# Thí nghiệm 2: chỉ giả thuyết thứ ba dự đoán ngược lại
print(expected_information(prior, [[0.95, 0.05], [0.95, 0.05], [0.05, 0.95]]))  # 0.65 bit
```

Thí nghiệm 1 gần như chắc chắn "thành công" và không dạy gì. Rất nhiều thí nghiệm trong nhật ký của mọi người thuộc loại này: chạy thêm một bộ dữ liệu mà ai cũng đoán được kết quả.

## Từ câu hỏi đến bảng dự đoán

Công cụ trung tâm của bài là bảng này. Viết **trước khi** chạy bất cứ thứ gì.

**Tình huống giả định.** Thêm mô-đun C vào mô hình thì độ chính xác tăng 1,5 điểm. Vì sao?

| | Bỏ C, giữ số tham số | Thay C bằng nhiễu cùng cỡ | Tăng ngân sách tinh chỉnh cho baseline |
|---|---|---|---|
| H1: cơ chế của C có tác dụng | giảm | giảm | baseline không đuổi kịp |
| H2: chỉ do thêm tham số | **không giảm** | không giảm | baseline không đuổi kịp |
| H3: do được tinh chỉnh kỹ hơn | không giảm | không giảm | **baseline đuổi kịp** |

Mỗi cột là một thí nghiệm. Cột có mọi ô giống nhau thì bỏ. Cột tách được nhiều giả thuyết nhất với chi phí thấp nhất thì chạy trước.

## Đối chứng

- **Đối chứng âm:** nơi hiệu ứng **không được** xuất hiện. Nếu nó xuất hiện, quy trình đo có vấn đề. Ví dụ: xáo trộn nhãn rồi huấn luyện lại, độ chính xác phải về mức ngẫu nhiên.
- **Đối chứng dương:** nơi hiệu ứng **phải** xuất hiện. Nếu không thấy, phép đo không đủ nhạy. Ví dụ: cài một tín hiệu mạnh đã biết rồi xem quy trình có tìm ra không.

Feynman kể câu chuyện về một thí nghiệm chuột trong hành lang có nhiều cửa. Người làm thí nghiệm loại dần từng manh mối mà chuột có thể dùng, từ mùi, ánh sáng đến tiếng vang của sàn, cho tới khi biết chắc chuột dựa vào cái gì. Theo ông, đó mới là thí nghiệm làm cho các thí nghiệm sau có nghĩa ([Feynman, 1974](https://calteches.library.caltech.edu/51/2/CargoCult.htm)). Trong học máy, mô hình "học đường tắt" chính là con chuột nghe tiếng sàn ([Geirhos và cộng sự, 2020](https://arxiv.org/abs/2004.07780)).

## Khi có AI tham gia

- **AI giỏi mở rộng danh sách giả thuyết.** Dùng sau khi đã viết danh sách của mình: "Đây là ba giả thuyết. Cho thêm ba cách giải thích khác cho cùng dữ liệu, gồm ít nhất một cách tầm thường như lỗi code hay khác biệt tiền xử lý."
- **AI dễ đề xuất thí nghiệm xác nhận.** Khi nhận gợi ý thí nghiệm, điền ngay vào bảng dự đoán. Cột có mọi ô giống nhau thì từ chối.
- **Giữ bảng dự đoán ở phía mình.** Người điền bảng là người hiểu giả thuyết. Nhờ AI điền thì mất đúng phần cần học.

## Hiểu sai thường gặp

- **"Ablation là đủ để nói về cơ chế."** Bỏ hẳn một phần mà không bù số tham số, rồi thấy giảm, chỉ nói phần đó đang được dùng. Phép đó không tách H1 với H2. Cột đầu của bảng trên tách được vì giữ nguyên số tham số.
- **"Thí nghiệm thất bại là lãng phí."** Thí nghiệm loại được một giả thuyết là thí nghiệm thành công. Lãng phí là thí nghiệm không loại được gì.
- **"Nhiều thí nghiệm thì nhiều bằng chứng."** Mười thí nghiệm độc lập, mỗi cái 0 bit, cộng lại vẫn là 0 bit.

## Việc mang về

Với kết quả gần nhất mà mình thích, viết ba giả thuyết thay thế, trong đó ít nhất một cái tầm thường. Lập bảng dự đoán với ba thí nghiệm. Chạy cột rẻ nhất có phân biệt được.

## Bài tập

1. **(Dễ)** Chơi lại trò 2-4-6 với quy luật 2 và 3, lần này mỗi bộ thứ hai phải là bộ mình nghĩ là sai. So số lượt.
2. **(Trung bình)** Mô hình đạt 95% trên bài toán phân loại ảnh y tế. Nêu ba "tiếng sàn" mà mô hình có thể đang nghe, và một thí nghiệm cho mỗi cái.
3. **(Khó)** Hai giả thuyết có tiên nghiệm 0,9 và 0,1. Thí nghiệm A cho kết quả dương với xác suất 0,9 nếu H1 đúng và 0,1 nếu H2 đúng. Tính thông tin kỳ vọng. Vì sao nó nhỏ hơn trường hợp tiên nghiệm 0,5 và 0,5? Điều này nói gì về việc kiểm tra những điều ai cũng tin?

[Lời giải phần C](../loi-giai/c.md)
