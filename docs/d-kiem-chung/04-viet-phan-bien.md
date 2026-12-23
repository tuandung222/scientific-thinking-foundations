# D4. Viết, phản biện và mức độ khẳng định

**Câu hỏi của bài.** Viết để làm gì khi AI viết trôi chảy hơn, và phần nào của bài viết phải tự tay làm?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    1. Viết tóm tắt đề tài của mình trong đúng năm câu: bối cảnh, khoảng trống, việc đã làm, kết quả kèm số, ý nghĩa.
    2. Gạch chân mỗi chỗ phải dừng lại suy nghĩ. Chỗ đó là do thiếu chữ hay do chưa rõ ý?

## Viết là một công cụ suy nghĩ

Những chỗ vấp trong phần khởi động thường là chỗ lập luận chưa xong. Nếu AI viết hộ, đoạn văn sẽ trôi chảy qua đúng chỗ đó, và lỗ hổng không còn dấu vết. Vì thế:

| Phần | Ai viết bản đầu |
|---|---|
| Tuyên bố chính, lập luận, giới hạn, thảo luận | **Tự viết**, kể cả khi vụng |
| Phương pháp | Tự viết khung. AI có thể đối chiếu với code để tìm chỗ thiếu |
| Công trình liên quan | Tự viết từ bảng tuyên bố (bài [C2](../c-thiet-ke/02-doc-tai-lieu.md)) |
| Ngữ pháp, độ dài, định dạng, dịch | AI làm được. Đọc lại từng câu để bắt chỗ đổi nghĩa |

## Bộ khung của một lập luận

Trước khi viết văn, viết danh sách này. Mỗi dòng một câu.

```text
Tuyên bố chính:
  Bằng chứng 1:  (hình/bảng nào, con số nào)
  Bằng chứng 2:
Phản biện mạnh nhất:
  Trả lời:       (thí nghiệm nào, hoặc thừa nhận)
Điều kiện:       (đúng ở đâu, chưa biết ở đâu)
Điều sẽ làm tuyên bố này sai:
```

Không điền được dòng "phản biện mạnh nhất" thì chưa sẵn sàng viết.

## Mức độ khẳng định khớp với bằng chứng

| Bằng chứng | Động từ dùng được | Động từ quá mức |
|---|---|---|
| Một phép so sánh, một bộ dữ liệu | đạt, cao hơn, trong thiết lập này | vượt trội, tổng quát |
| Nhiều bộ dữ liệu, nhiều seed | nhất quán cao hơn trên các bộ đã thử | luôn, mọi |
| Ablation | phụ thuộc vào, có đóng góp | giải thích, chứng minh cơ chế |
| Tương quan | đi kèm với | làm tăng, giúp, nhờ |
| Lập luận chưa kiểm tra | có thể, một giả thuyết là | cho thấy |

[Lipton và Steinhardt (2018)](https://arxiv.org/abs/1807.03341) nêu các xu hướng đáng lo trong bài báo học máy, hai trong số đó là trộn lẫn giải thích với phỏng đoán và không chỉ ra nguồn gốc thật của cải thiện. Cách sửa rất rẻ: tách riêng hai đoạn có nhãn **Kết quả** và **Giả thuyết giải thích**.

## Phần giới hạn trung thực

Một phần giới hạn có ích trả lời ba câu:

1. Điều gì, **nếu biết**, sẽ khiến người đọc bớt tin kết quả này?
2. Kết quả này **không** nên được dùng để làm gì?
3. Đã thử gì mà không thành?

Feynman đặt chuẩn cao hơn thông lệ: báo cáo mọi thứ có thể làm kết quả của mình mất hiệu lực, không chỉ những gì có vẻ đúng ([Feynman, 1974](https://calteches.library.caltech.edu/51/2/CargoCult.htm)).

## Phản biện một bài viết

Phản biện tốt gồm bốn phần, theo thứ tự:

1. **Tóm tắt tuyên bố** theo cách mà tác giả sẽ gật đầu.
2. **Điều bài làm được.** Cụ thể.
3. **Vấn đề chính**, tối đa ba. Mỗi vấn đề: tuyên bố nào bị ảnh hưởng, vì sao, và thí nghiệm hoặc sửa đổi nào sẽ giải quyết.
4. **Vấn đề nhỏ.**

Nên luyện phản biện bản thảo của chính mình, sau khi để nguội ít nhất ba ngày.

## Khi có AI tham gia

- **Nhờ AI phản biện sau khi đã tự phản biện.** So hai danh sách. Điều AI thấy mà mình không thấy là bài học. Điều mình thấy mà AI không thấy là giá trị của mình.
- **Không đưa bản thảo mật của người khác cho công cụ bên ngoài** khi chưa được phép. Đọc quy định của hội nghị hoặc tạp chí trước. Quy định khác nhau và thay đổi thường xuyên.
- **Khai báo việc dùng AI** theo yêu cầu của nơi nộp. Khi không có yêu cầu, một câu đủ dùng: AI được dùng cho việc gì, tác giả đã kiểm tra bằng cách nào.
- **Soát hiện tượng tăng cấp khẳng định.** Sau khi nhờ AI sửa văn, so bản trước và bản sau, tìm mọi chỗ "có thể" biến thành "cho thấy", và mọi điều kiện bị mất.

## Hiểu sai thường gặp

- **"Viết là khâu cuối."** Viết bản tóm tắt năm câu ngay khi bắt đầu, sửa mỗi tháng. Câu nào không viết được cho biết cần làm thí nghiệm gì.
- **"Nêu giới hạn là tự hại."** Người phản biện giỏi sẽ tìm ra. Tự nêu thì được chọn cách diễn đạt và cho thấy mình đã nghĩ tới.
- **"Văn hay thì ý rõ."** Văn trôi chảy không còn là tín hiệu của suy nghĩ kỹ, vì giờ đây nó gần như miễn phí.

## Việc mang về

Điền bộ khung lập luận cho đề tài hiện tại, bằng tay. Đưa riêng dòng "phản biện mạnh nhất" cho một đồng nghiệp và hỏi họ có phản biện mạnh hơn không.

## Bài tập

1. **(Dễ)** Hạ mức khẳng định: "Kết quả chứng minh mô-đun giúp mô hình hiểu ngữ nghĩa, vượt trội mọi phương pháp hiện có." Bằng chứng: cao hơn 0,8 điểm trên một bộ dữ liệu, 3 seed.
2. **(Trung bình)** Viết phản biện bốn phần cho một bài báo trên arXiv trong 90 phút, không dùng AI. Sau đó nhờ AI phản biện cùng bài. Lập bảng so sánh.
3. **(Khó)** Lấy một đoạn thảo luận do mình viết, nhờ AI "viết lại cho học thuật hơn". Đánh dấu mọi thay đổi về nghĩa, phân loại theo bảng mức độ khẳng định. Tỉ lệ thay đổi theo hướng mạnh hơn là bao nhiêu?

[Lời giải phần D](../loi-giai/d.md)
