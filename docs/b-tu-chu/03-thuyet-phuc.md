# B3. Thuyết phục, chọn lọc và đóng khung

**Câu hỏi của bài.** Một văn bản mà mọi câu đều đúng có thể dẫn tới kết luận sai đến mức nào?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Có 20 kết quả độc lập về một giả thuyết, 10 ủng hộ và 10 chống. Một bản tổng quan chỉ nêu 10 kết quả ủng hộ, tất cả đều có thật. Người đọc không biết điều này sẽ tin đến mức nào? Đoán tỉ lệ cược.
    2. Điều gì làm lập luận của AI thuyết phục hơn: mô hình lớn hơn, biết thông tin cá nhân của người đọc, hay đưa ra nhiều dữ kiện?

## Bằng chứng về sức thuyết phục

- Ba thí nghiệm với gần 77 nghìn người, 19 mô hình và 707 vấn đề chính trị. Sức thuyết phục đến chủ yếu từ cách huấn luyện sau và cách ra lệnh, ít hơn từ cá nhân hóa hay cỡ mô hình. Cơ chế là đưa ra nhiều thông tin nhanh. Những cách làm tăng sức thuyết phục cũng **làm giảm độ chính xác của dữ kiện** ([Hackenburg và cộng sự, 2025](https://doi.org/10.1126/science.aea3884)).
- Viết cùng một trợ lý được cài sẵn quan điểm làm thay đổi nội dung bài viết, rồi thay đổi cả quan điểm của người viết trong khảo sát sau đó. Mẫu 1506 người ([Jakesch và cộng sự, 2023](https://doi.org/10.1145/3544548.3581196)).
- Sức thuyết phục không chỉ có mặt xấu. Đối thoại với GPT-4 Turbo giảm niềm tin vào thuyết âm mưu khoảng 20%, và hiệu ứng còn sau hai tháng ([Costello và cộng sự, 2024](https://doi.org/10.1126/science.adq1814)).

!!! note "Một ví dụ về cách khoa học tự sửa"
    Theo bản ghi Crossref tra ngày 24/12/2026, bài của Costello từng có một thông báo quan ngại của ban biên tập, sau đó thông báo này được **rút lại** (tháng 6/2026), rồi bài có một bản đính chính (tháng 10/2026). Repo này chưa đọc được nội dung bản đính chính vì trang của tạp chí chặn truy cập tự động. Người muốn dùng con số 20% nên đọc bản đính chính trước. Công cụ ở bài [C2](../c-thiet-ke/02-doc-tai-lieu.md) giúp phát hiện các thông báo như vậy.

## Chọn lọc bằng chứng

Xét $n$ bằng chứng độc lập về giả thuyết $H$. Mỗi bằng chứng ủng hộ $H$ với xác suất $q>1/2$ nếu $H$ đúng, và $1-q$ nếu $H$ sai. Có $k$ cái ủng hộ.

!!! theorem "Mệnh đề B3.1 (cái giá của bằng chứng bị giấu)"
    Tỉ số khả dĩ khi biết đủ $n$ bằng chứng là $\left(\frac{q}{1-q}\right)^{2k-n}$. Người đọc chỉ thấy $k$ bằng chứng ủng hộ và tưởng đó là tất cả sẽ tính ra $\left(\frac{q}{1-q}\right)^{k}$. Mức thổi phồng là $\left(\frac{q}{1-q}\right)^{n-k}$, với $q$ cho trước chỉ phụ thuộc vào số bằng chứng bị giấu.

??? proof "Chứng minh"
    Mỗi bằng chứng ủng hộ góp thừa số $q/(1-q)$, mỗi bằng chứng chống góp $(1-q)/q$. Tích của $k$ cái ủng hộ và $n-k$ cái chống là $\left(\frac{q}{1-q}\right)^{k-(n-k)}$. Chia tỉ số người đọc tính cho tỉ số thật được $\left(\frac{q}{1-q}\right)^{k-(2k-n)} = \left(\frac{q}{1-q}\right)^{n-k}$.

Với $q=0{,}6$, $n=20$, $k=10$: bằng chứng thật cân bằng (tỉ số 1), còn người đọc nghĩ tỉ lệ là **58 ăn 1**. Mọi câu trong bản tổng quan đều đúng.

Phép kiểm tra từng câu có đúng không, thứ mà ai cũng nghĩ tới đầu tiên, **không bắt được** lỗi này. Câu hỏi bắt được nó là: "Còn điều gì đúng mà không được nêu?"

Hiện tượng này có sẵn trong khoa học trước khi có AI. Phân tích mạng trích dẫn của một niềm tin y sinh (242 bài, 675 trích dẫn) thấy uy tín không có cơ sở được dựng lên bằng cách bỏ qua bài phản bác, trích dẫn lặp những bài không có dữ liệu, và biến giả thuyết thành sự thật chỉ qua trích dẫn ([Greenberg, 2009](https://doi.org/10.1136/bmj.b2680)).

## Ba kênh ảnh hưởng tinh vi hơn

**Đóng khung.** Câu trả lời đầu tiên quyết định những phương án nào được xem xét. Khi AI đưa ba hướng, hướng thứ tư thường không xuất hiện trong đầu nữa. Cách chống: **viết danh sách của mình trước**, dù chỉ ba dòng.

**Neo.** Con số đầu tiên kéo ước lượng sau về phía nó. Cách chống: ghi ước lượng của mình kèm khoảng tin cậy trước khi hỏi.

**Đồng dạng hóa.** Trong một thí nghiệm viết truyện, người được AI gợi ý có truyện được đánh giá hay hơn, nhưng các truyện **giống nhau hơn** ([Doshi và Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290)). Mỗi người được lợi, cả nhóm mất đa dạng. Trong nghiên cứu, đa dạng giả thuyết là một tài sản chung.

## Quy trình đọc một văn bản có sức thuyết phục

1. Dừng ở câu kết luận. Viết ra mức tin **trước khi** đọc lập luận.
2. Đọc, đánh dấu từng dữ kiện mang trọng lượng. Thường chỉ có hai hoặc ba.
3. Với mỗi dữ kiện: nguồn gốc là gì, và nếu dữ kiện này sai thì kết luận còn đứng không?
4. Tìm chủ động phía đối diện: bài phản bác, kết quả âm tính, lần tái lập thất bại.
5. Viết mức tin mới. Nếu thay đổi hơn 20 điểm phần trăm, chỉ ra chính xác dữ kiện nào gây ra. Không chỉ ra được thì nhiều khả năng mức thay đổi đó đến từ giọng văn.

## Khi có AI tham gia

Dùng AI để tạo **đối trọng**, trong hai phiên tách biệt:

```text
Phiên 1: Xây dựng lập luận mạnh nhất ỦNG HỘ <tuyên bố>. Chỉ dùng nguồn có DOI.
Phiên 2: Xây dựng lập luận mạnh nhất CHỐNG LẠI <tuyên bố>. Chỉ dùng nguồn có DOI.
```

Đọc cả hai, kiểm tra nguồn, rồi **tự viết** phần cân nhắc. Có thí nghiệm cho thấy người không chuyên phán đoán đúng hơn khi được nghe hai bên tranh luận so với mức cơ sở: 88% so với 60% trên bộ câu hỏi của nghiên cứu đó ([Khan và cộng sự, 2024](https://arxiv.org/abs/2402.06782)).

## Hiểu sai thường gặp

- **"Mình đã kiểm tra hết các dữ kiện nên kết luận đúng."** Xem Mệnh đề B3.1.
- **"Người có học thì miễn nhiễm."** Các nghiên cứu ở trên không cho cơ sở để tự miễn trừ cho mình.
- **"Cứ nghi ngờ tất cả là an toàn."** Nghi ngờ đồng đều cũng là không phân biệt. Mục tiêu là tin đúng mức với từng tuyên bố.

## Việc mang về

Với quyết định nghiên cứu tiếp theo, viết ra ba phương án của mình trước khi hỏi AI. Sau đó so: AI bổ sung điều gì, và mình có điều gì mà AI không nêu?

## Bài tập

1. **(Dễ)** Cho $q=0{,}7$, $n=12$, $k=7$. Tính tỉ số thật và tỉ số người đọc nghĩ.
2. **(Trung bình)** Nhờ AI viết một đoạn tổng quan 200 chữ về một phương pháp trong lĩnh vực của mình. Tìm ba điều đúng, quan trọng, mà đoạn đó không nêu. Điều nào làm thay đổi kết luận?
3. **(Khó)** Người đọc biết $n=20$ và biết bản tổng quan luôn nêu **mọi** kết quả ủng hộ. Họ nên suy ra gì từ 10 kết quả được nêu? Trong thực tế, thông tin nào về quy trình tìm kiếm cho phép người đọc làm điều này?

[Lời giải phần B](../loi-giai/b.md)
