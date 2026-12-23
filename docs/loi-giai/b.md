# Lời giải phần B

## B1

**Bài 1.** Nguy cơ từ cao xuống thấp: xem AI chứng minh từng bước, đọc tóm tắt do AI viết, tự chứng minh rồi nhờ AI soi. Xem chứng minh từng bước xếp đầu vì mỗi bước đều hiểu được nên dễ lầm rằng cả lập luận tự làm được. Hai mục đầu có thể đổi chỗ tùy lập luận. Mục cuối chắc chắn thấp nhất vì việc tạo ra lời giải đã xảy ra trước.

**Bài 2.** Một thiết kế dùng được: chọn 10 khái niệm và viết sẵn tiêu chí chấm cho từng khái niệm từ tài liệu gốc. Tự chấm mức hiểu (1 đến 7). Viết lời giải thích với tài liệu đã đóng. Chấm theo tiêu chí, tốt nhất nhờ người khác. So hai điểm sau khi đưa về cùng thang. Tự chấm phải **trước** khi viết, vì viết xong sẽ thay đổi cảm nhận. Tiêu chí phải viết **trước** khi làm bài, nếu không sẽ chấm nương tay.

**Bài 3.** Cơ chế 1: AI thật sự giúp công bố nhanh, và nó giúp nhiều nhất ở vùng có sẵn dữ liệu lớn, nên mọi người dồn về đó. Cơ chế 2: người nhiều nguồn lực vừa tiếp cận AI sớm vừa vốn đã công bố nhiều, và họ vốn làm ở những chủ đề đang nóng. Phân biệt bằng dữ liệu theo thời gian của cùng một người trước và sau khi bắt đầu dùng AI, so với người tương đồng chưa dùng, hoặc bằng những đợt tiếp cận công cụ gần như ngẫu nhiên. Cơ chế 1 dự đoán bước nhảy sau khi bắt đầu dùng, cơ chế 2 thì không.

## B2

**Bài 1.** Trợ lý nịnh theo:

$$\Lambda_+ = \frac{0{,}6+0{,}4\cdot0{,}8}{0{,}6+0{,}4\cdot0{,}2} = \frac{0{,}92}{0{,}68}\approx1{,}35$$

Người trung thực đúng 65%: $0{,}65/0{,}35\approx1{,}86$. Người kém hơn nhưng trung thực cho lời đồng ý đáng giá hơn.

**Bài 2.** Phán đoán riêng của AI chỉ khớp với một trong hai vế. Nó đồng ý với cả hai khi và chỉ khi nó lặp lại ý người hỏi ở vế còn lại, tức với xác suất $s$. Vì vậy tỉ lệ số câu mà AI đồng ý cả hai vế ước lượng trực tiếp $s$ (với giả định phán đoán riêng của nó ổn định giữa hai phiên). Với 10 câu, nếu thấy 4 lần, khoảng tin cậy 95% trải từ khoảng 12% đến 74%. Kết luận hợp lý: có hiện tượng, chưa biết mức độ.

**Bài 3.** Lấy $s=0$ cho gọn. Xác suất AI phản đối là:

- khi người hỏi đúng: $f+(1-f)(1-c)$,
- khi người hỏi sai: $f+(1-f)c$.

Tỉ số khả dĩ cho "người hỏi sai" là $\frac{f+(1-f)c}{f+(1-f)(1-c)}$, đúng dạng của $\Lambda_+$ với $f$ thay cho $s$. Nó về 1 khi $f\to1$. Ra lệnh "phản biện thật gay gắt" đẩy $f$ lên và phá giá trị của phản đối. Nên hỏi trung tính: "có lỗi hay không".

Với $s$ bất kỳ, tỉ số là

$$\frac{f+(1-f)(1-s)c}{f+(1-f)(1-s)(1-c)}$$

Khi $f>0$, lời phản đối không còn miễn nhiễm với tính nịnh theo: tỉ số về 1 khi $f\to1$ hoặc khi $s\to1$. Ví dụ $c=0{,}8$ và $f=0{,}2$ cho 2,33 ở $s=0$ và 1,86 ở $s=0{,}5$.

## B3

**Bài 1.** $q/(1-q) = 7/3$. Tỉ số thật: $(7/3)^{2\cdot7-12} = (7/3)^2\approx 5{,}4$. Người đọc nghĩ: $(7/3)^7\approx 377$.

**Bài 2.** Bài này không có đáp án chung. Tiêu chí tự chấm: ba điều tìm được phải có nguồn, và ít nhất một điều phải thuộc loại **điều kiện** (khi nào phương pháp không dùng được). Nếu cả ba chỉ là chi tiết phụ, tìm tiếp ở phần giới hạn và phụ lục của bài gốc.

**Bài 3.** Người đọc suy ra 10 kết quả còn lại không ủng hộ, và tính lại được tỉ số đúng bằng 1. Nói cách khác, quy trình chọn lọc **biết rõ** thì sửa được. Trong thực tế, thông tin cần có là: tìm ở cơ sở dữ liệu nào, từ khóa gì, tiêu chí nhận và loại, bao nhiêu bài bị loại và vì sao. Đây là lý do các bài tổng quan hệ thống phải công bố quy trình tìm kiếm.

## B4

**Bài 1.** Biểu thức chính quy: tầng 1, nếu có test. Sửa ngữ pháp: tầng 1, nếu đọc lại để bắt chỗ đổi nghĩa. Chọn kiểm định: tầng 2, vì chọn sai thì người không biết thống kê không nhận ra. Chọn đề tài: tầng 3.

**Bài 2.** Lỗi còn lọt: $5\%\times(1-0{,}2\cdot0{,}7)=4{,}3\%$. Soát 40%: $5\%\times(1-0{,}28)=3{,}6\%$. Bắt hết lỗi trong phần soát: $5\%\times(1-0{,}2) = 4{,}0\%$. Tăng tỉ lệ soát lợi hơn. Soát 20% chỉ giảm được 14% số lỗi: công dụng chính của nó là **ước lượng** tỉ lệ lỗi.

**Bài 3.** Khác biệt có thể giải thích: thiết kế (quan sát trước sau, so với tiến cứu), biến đo (u tuyến, so với polyp từ 5 mm), người tham gia, thời gian tiếp xúc với AI, cách bệnh nhân được phân vào ca không dùng AI, và lực thống kê. Nghiên cứu phân xử: chia ngẫu nhiên bác sĩ vào nhóm dùng AI hoặc không trong vài tháng, sau đó tất cả làm ca không AI. Biến đo chính là tỉ lệ phát hiện u tuyến ở giai đoạn cuối. Bệnh nhân được phân ngẫu nhiên. Cỡ mẫu tính theo mức giảm nhỏ nhất đáng lo về lâm sàng, có xét việc ca bệnh cùng bác sĩ tương quan với nhau.
