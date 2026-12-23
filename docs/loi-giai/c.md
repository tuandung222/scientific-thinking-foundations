# Lời giải phần C

## C1

**Bài 1.** Ví dụ, không phải đáp án duy nhất:

- "Với câu hỏi tiếng Việt có dấu bị gõ thiếu, chuẩn hóa dấu trước khi tìm kiếm có tăng tỉ lệ tìm đúng tài liệu hơn việc tinh chỉnh mô hình embedding không?"
- "Học sinh được AI gợi ý thay vì đưa đáp án có giữ được điểm thi không công cụ sau bốn tuần không?"
- "Ở cùng dung lượng bộ nhớ, lượng tử hóa hay cắt tỉa làm mất nhiều khả năng suy luận nhiều bước hơn?"

Mỗi câu có ít nhất hai đáp án, và mỗi đáp án dẫn tới hành động khác.

**Bài 2.** Tiêu chí tự chấm: câu hỏi viết lại chỉ được chứa những gì có trong bảng kết quả (bộ dữ liệu, baseline, biến đo). Khoảng cách giữa câu này với câu trong phần giới thiệu chính là phần khái quát chưa được chứng minh.

**Bài 3.** Kết quả thường gặp cần kiểm tra trên chính danh sách của mình: số ý khác nhau thật sự ít hơn 20, và hai phiên trùng nhau nhiều. So với danh sách của đồng nghiệp để biết sự đa dạng đến từ đâu.

## C2

**Bài 1.** Câu tuyên bố phải chứa: làm gì, trên cái gì, được bao nhiêu. Nếu chỉ viết được "đề xuất một phương pháp mới cho X" thì lượt 1 chưa xong.

**Bài 2.** Xem [lời giải hồ sơ](ho-so.md).

**Bài 3.** Những kiểu đổi nghĩa hay gặp: mất điều kiện (từ "trong nhóm A" thành "nói chung"), đổi loại đại lượng (từ tương đối sang tuyệt đối), đổi mức chắc chắn (từ "có thể" thành "là"), và nguồn cuối chuỗi là một ước lượng miệng hoặc một bài không có dữ liệu.

## C3

**Bài 1.** Quy luật 2 (tổng chẵn) dễ bị bỏ lỡ nếu chỉ thử các bộ toàn số chẵn như ví dụ, vì tổng của chúng luôn chẵn. Quy luật 3 (nhỏ hơn 100) không thể tìm ra nếu chỉ thử số nhỏ. Bộ thử có ích nhất là bộ khác hẳn ví dụ ban đầu: số âm, số lẻ, số rất lớn, thứ tự đảo. Khi so số lượt, đếm riêng những lượt nhận câu trả lời "không đúng": đó thường là những lượt loại được giả thuyết đang giữ.

**Bài 2.** Ví dụ: (1) dấu chữ hoặc nhãn máy chụp ở góc ảnh: che góc ảnh rồi đo lại; (2) bệnh viện nguồn khác nhau giữa hai lớp: chia tập test theo bệnh viện chưa thấy; (3) tư thế chụp khác nhau giữa bệnh nhân nặng và nhẹ: so trong nhóm cùng tư thế. Đối chứng âm chung: chỉ đưa phần nền của ảnh cho mô hình, điểm phải về mức ngẫu nhiên.

**Bài 3.** `expected_information([0.9, 0.1], [[0.9, 0.1], [0.1, 0.9]])` cho khoảng 0,21 bit, so với 0,53 bit ở tiên nghiệm 0,5 và 0,5. Điều đã gần chắc chắn thì còn ít bất định để giảm, nên thông tin kỳ vọng nhỏ. Kiểm tra một niềm tin phổ biến **thường** cho ít thông tin. Nó vẫn đáng làm khi hậu quả của việc sai lớn, hoặc khi mức 0,9 kia chưa từng được đo mà chỉ do nhiều người nhắc lại.

## C4

**Bài 1.** (a) Trung gian. (b) Gây nhiễu, nếu năm học ảnh hưởng đến cả mức dùng AI lẫn điểm. (c) Va chạm.

**Bài 2.** Xem [lời giải hồ sơ](ho-so.md).

**Bài 3.** Tương quan khoảng $-0{,}47$ ở mức nhận 50%, $-0{,}71$ ở 10%, $-0{,}82$ ở 1%. Chọn càng gắt, phương sai của tổng điểm trong nhóm được chọn càng nhỏ, tức $v$ càng nhỏ, và $(v-1)/(v+1)$ tiến về $-1$. Ở những nơi tuyển chọn gắt nhất, sự đánh đổi giả trông rõ nhất.

## C5

**Bài 1.** $1-(1-0{,}04)^{12}\approx 0{,}39$. Một kết quả $p=0{,}04$ trong 12 phép so sánh là chuyện bình thường khi không có gì.

**Bài 2.** Khoảng 176 người mỗi nhóm. Với 50 mỗi nhóm, lực chỉ khoảng 32%. Các lựa chọn: dùng thiết kế theo cặp để giảm nhiễu, đổi sang biến đo ít nhiễu hơn, góp dữ liệu với nhóm khác, hoặc đổi câu hỏi. Lựa chọn tồi là cứ chạy rồi diễn giải kết quả có ý nghĩa như bình thường, vì theo Mệnh đề C5.2 kết quả đó sẽ bị thổi phồng.

**Bài 3.** Khi cho phép báo cáo riêng từng nhóm con ở mọi lối rẽ cũ, một mô phỏng 20.000 lần cho khoảng 54%, tăng từ 31%. Con số cụ thể phụ thuộc cách cài đặt. Điều cần thấy: thêm một biến chia nhóm vô nghĩa đủ để đưa xác suất "phát hiện" lên hơn một nửa.
