# A2. Tuyên bố, bằng chứng và phép thử nghiêm khắc

**Câu hỏi của bài.** Khi nào một kết quả thật sự ủng hộ một tuyên bố, và khi nào nó chỉ không mâu thuẫn với tuyên bố đó?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. "Phương pháp đề xuất giúp mô hình hiểu ngữ cảnh tốt hơn." Kết quả nào sẽ khiến câu này **sai**?
    2. Một phép thử cho kết quả đẹp. Cần biết thêm đúng một con số để đánh giá sức nặng của nó. Đó là con số gì?
    3. Thí nghiệm cho kết quả ngược với dự đoán. Có bắt buộc phải bỏ giả thuyết không?

## Bốn loại tuyên bố

| Loại | Ví dụ | Cần gì để ủng hộ |
|---|---|---|
| Mô tả | Mô hình A đạt 81% trên bộ dữ liệu X | Phép đo đúng, kèm độ bất định |
| So sánh | A tốt hơn B | Điều kiện so sánh công bằng, tính cả nhiễu (bài [D2](../d-kiem-chung/02-danh-gia-mo-hinh.md)) |
| Nhân quả | A tốt hơn B **vì** có thành phần C | Can thiệp vào C trong khi giữ nguyên phần khác (bài [C4](../c-thiet-ke/04-nhan-qua.md)) |
| Khái quát | Thành phần C có ích cho mọi mô hình loại này | Nhiều bối cảnh, gồm cả bối cảnh được chọn để làm khó |

Lỗi phổ biến trong bài báo, và trong văn bản do AI viết, là đưa bằng chứng của hàng trên rồi viết kết luận của hàng dưới. Thói quen đầu tiên cần rèn: đọc một câu kết luận thì hỏi ngay nó thuộc hàng nào, và bằng chứng kèm theo thuộc hàng nào.

## Từ câu mơ hồ đến câu có thể sai

Popper đề xuất dùng khả năng bị bác bỏ làm tiêu chuẩn: một lý thuyết khoa học phải **cấm** một điều gì đó xảy ra. Lý thuyết giải thích được mọi kết quả thì không nói gì về thế giới ([SEP: Karl Popper](https://plato.stanford.edu/entries/popper/)).

Áp dụng cho câu mở đầu bài:

> Mơ hồ: phương pháp giúp mô hình hiểu ngữ cảnh tốt hơn.
>
> Có thể sai: trên các câu hỏi mà đáp án nằm cách câu hỏi hơn 4000 token, phương pháp tăng độ chính xác ít nhất 2 điểm so với baseline được tinh chỉnh với cùng ngân sách, đo trên 5 seed.

Câu thứ hai dễ bị bác bỏ hơn. Chính vì thế, nếu nó đứng vững thì nó nói được nhiều hơn.

## Sức nặng của một phép thử

Một phép thử là **nghiêm khắc** với tuyên bố H nếu nó có khả năng cao cho kết quả xấu khi H sai. Mệnh đề sau định lượng ý này.

!!! theorem "Mệnh đề A2.1 (sức nặng của việc vượt qua phép thử)"
    Gọi $\beta = P(\text{qua} \mid H)$ và $\alpha = P(\text{qua} \mid \neg H)$. Khi phép thử cho kết quả "qua":

    $$\frac{P(H \mid \text{qua})}{P(\neg H \mid \text{qua})} = \frac{\beta}{\alpha}\cdot\frac{P(H)}{P(\neg H)}.$$

    Nếu $\alpha = \beta$ thì việc vượt qua phép thử không thay đổi gì, dù $\beta = 1$.

??? proof "Chứng minh"
    Theo công thức Bayes, $P(H \mid \text{qua}) = \beta P(H) / P(\text{qua})$ và $P(\neg H \mid \text{qua}) = \alpha P(\neg H)/P(\text{qua})$. Chia vế theo vế, $P(\text{qua})$ triệt tiêu. Khi $\alpha=\beta$, tỉ số khả dĩ $\beta/\alpha$ bằng 1.

Tỉ số $\beta/\alpha$ gọi là **tỉ số khả dĩ**. Nó trả lời câu dự đoán số 2: con số cần biết thêm là xác suất thấy kết quả đẹp này **nếu tuyên bố sai**.

Ví dụ. Cho AI đọc một chứng minh và nó trả lời "đúng". Nếu nó nói "đúng" với 95% chứng minh đúng và cả 80% chứng minh sai, tỉ số khả dĩ chỉ là $0{,}95/0{,}80 \approx 1{,}19$. Câu trả lời tự tin đó gần như không mang thông tin. Bài [B2](../b-tu-chu/02-ninh-theo.md) khai triển trường hợp này.

## Bác bỏ trong thực tế

Một giả thuyết không bao giờ tự nó đưa ra dự đoán. Nó cần các giả định phụ: code không lỗi, thiết bị đúng, dữ liệu sạch. Khi dự đoán thất bại, logic chỉ cho biết **có gì đó trong cả nhóm** sai, không chỉ ra cái nào. Đây là vấn đề Duhem ([SEP: Underdetermination](https://plato.stanford.edu/entries/scientific-underdetermination/)).

Hai ví dụ lịch sử đi theo hai hướng. Quỹ đạo sao Thiên Vương lệch so với cơ học Newton. Các nhà thiên văn giữ lý thuyết, giả định có một hành tinh chưa biết, và tìm ra sao Hải Vương. Quỹ đạo sao Thủy cũng lệch, cách làm tương tự thất bại, và lần này phải đợi thuyết tương đối rộng.

Vì vậy câu trả lời cho dự đoán số 3 là không bắt buộc, với một điều kiện: giả định phụ được đưa thêm vào để cứu giả thuyết phải **tự nó kiểm tra được**. "Chắc do seed" là lời cứu vãn tồi nếu dừng ở đó. "Nếu do seed thì khi chạy thêm 10 seed, chênh lệch trung bình phải quay về phía đã dự đoán và khoảng tin cậy không chứa 0" là một dự đoán mới, và nó có thể sai.

## Khi có AI tham gia

Mô hình ngôn ngữ viết trôi chảy ở mọi mức khẳng định. Khi nhờ AI tóm tắt hay viết phần thảo luận, ba dấu hiệu sau cần soát:

- Động từ mạnh hơn bằng chứng: "chứng minh", "đảm bảo", "giúp hiểu" trong khi dữ liệu chỉ là một phép so sánh.
- Kết luận không có điều kiện: thiếu tên dữ liệu, thiếu ngân sách, thiếu số seed.
- Lời giải thích cơ chế đặt ngay sau con số như thể con số đã chứng minh cơ chế.

Câu lệnh có ích: "Liệt kê những kết quả sẽ khiến tuyên bố này sai. Với mỗi kết quả, thí nghiệm hiện tại có khả năng phát hiện không?" Tự trả lời trước khi hỏi.

## Hiểu sai thường gặp

- **"Dữ liệu phù hợp với giả thuyết" nghĩa là "dữ liệu ủng hộ giả thuyết".** Chỉ đúng khi dữ liệu đó **ít phù hợp hơn** với các giả thuyết khác.
- **"Không bác bỏ được thì là đúng."** Một phép thử có lực thấp hiếm khi bác bỏ được gì. Xem bài [C5](../c-thiet-ke/05-luc-thong-ke.md).
- **"Popper nói gặp một phản ví dụ là bỏ."** Về logic, một phản ví dụ thật là đủ. Trong thực hành, phản ví dụ có thể do đo sai, nên phải được lặp lại và kiểm tra.

## Việc mang về

Lấy tuyên bố chính của đề tài đang làm. Viết nó thành một câu có thể sai, kèm một con số, một điều kiện và một baseline. Dán câu này lên trang đầu của sổ tay nghiên cứu.

## Bài tập

1. **(Dễ)** Phân loại từng câu: (a) "Tăng số lớp làm loss giảm"; (b) "Loss của mô hình 12 lớp là 2,31"; (c) "Mô hình sâu luôn tốt hơn".
2. **(Trung bình)** Một bộ kiểm thử tự động do AI viết cho kết quả "100% qua". Dùng Mệnh đề A2.1 để giải thích cần biết gì thêm, rồi mô tả cách đo $\alpha$ bằng cách cố ý cài lỗi vào code.
3. **(Khó)** Tiên nghiệm cho một giả thuyết là 0,3. Phép thử thứ nhất có $\beta = 0{,}8$, $\alpha = 0{,}3$. Phép thử thứ hai có $\beta=0{,}9$, $\alpha=0{,}05$. Tính hậu nghiệm sau khi qua từng phép thử riêng lẻ. Phép thử thứ hai tốn gấp ba. Khi nào nên trả giá đó?

[Lời giải phần A](../loi-giai/a.md)
