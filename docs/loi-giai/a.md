# Lời giải phần A

## A1

**Bài 1.** Bastani, Shen và Tamkin, Becker cho phép kết luận nhân quả vì việc dùng AI được chia ngẫu nhiên. Phạm vi của kết luận vẫn bị giới hạn ở người tham gia, công cụ và loại việc trong nghiên cứu. Lee là khảo sát: mức tin AI và mức tư duy phản biện cùng do một người tự khai, có thể cùng bị chi phối bởi loại việc. Kosmyna có chia ba nhóm. Tóm tắt không nói rõ việc chia có ngẫu nhiên không, đây là điều đầu tiên cần tra trong toàn văn. Nếu có, so sánh giữa các nhóm cho phép kết luận nhân quả về **hoạt động não lúc viết**. Kết luận về hậu quả lâu dài thì không có cơ sở, vì không được đo.

**Bài 2.** Ví dụ: "Trong một thử nghiệm với gần một nghìn học sinh, nhóm luyện toán bằng GPT-4 không có rào chắn làm bài thi không công cụ kém hơn nhóm đối chứng 17%." Lỗi trong câu gốc: "khoa học chứng minh" (một nghiên cứu), "sinh viên" (học sinh phổ thông), thiếu điều kiện không rào chắn, và thiếu so với ai.

**Bài 3.** Người kỳ vọng AI giúp nhiều nhất từ chối tham gia, và những việc được kỳ vọng hưởng lợi nhiều nhất không được nộp. Phần còn lại là người và việc ít hưởng lợi, nên ước lượng lợi ích bị kéo **xuống**. Một thiết kế thay thế là chia ngẫu nhiên theo người hoặc theo tuần, để người tham gia không chọn được từng việc. Cái giá: số đơn vị ngẫu nhiên ít đi nên lực giảm, và người không muốn có tuần thiếu AI vẫn có thể bỏ cuộc.

## A2

**Bài 1.** (a) Nhân quả: "làm" ngụ ý can thiệp vào số lớp. (b) Mô tả. (c) Khái quát, với chữ "luôn" nên chỉ cần một phản ví dụ.

**Bài 2.** "100% qua" chỉ cho biết phép thử đã qua, chưa cho biết $\alpha$ hay $\beta$. Với bộ test viết đúng thì $\beta$ gần 1, nên sức nặng nằm ở $\alpha = P(\text{qua} \mid \text{code sai})$. Đo $\alpha$ bằng cách tạo nhiều phiên bản code có lỗi cài sẵn (đổi dấu, lệch một chỉ số, bỏ một điều kiện), chạy bộ test và đếm tỉ lệ phiên bản lỗi vẫn qua. Kỹ thuật này tên là kiểm thử đột biến. Nếu 40 trên 100 bản lỗi vẫn qua thì tỉ số khả dĩ nhiều nhất là $1/0{,}4=2{,}5$.

**Bài 3.** Sau phép thử một:

$$\frac{0{,}3\cdot0{,}8}{0{,}3\cdot0{,}8+0{,}7\cdot0{,}3}=0{,}53$$

Sau phép thử hai:

$$\frac{0{,}3\cdot0{,}9}{0{,}3\cdot0{,}9+0{,}7\cdot0{,}05}=0{,}885$$

Tỉ số khả dĩ lần lượt là 2,67 và 18. Nếu có thể lặp phép thử một ba lần **độc lập** thì tỉ số là $2{,}67^3 \approx 19$, ngang với một phép thử hai với cùng chi phí. Khi các lần lặp chia sẻ cùng một nguồn sai (thường là vậy), phép thử hai đáng giá hơn. Trả giá cao khi quyết định tiếp theo tốn kém và khó đảo ngược.

## A3

**Bài 1.** $\frac{(0{,}1)^2+(0{,}6)^2+(0{,}2)^2}{3} = \frac{0{,}41}{3}\approx 0{,}137$.

**Bài 2.** Có 20 giả thuyết đúng, phát hiện 16. Có 980 giả thuyết sai, 49 lọt qua. Tổng 65 kết quả "có ý nghĩa", trong đó 49 cái sai, tức 75%. Muốn phần đúng đạt 80%: $16/(16+980\alpha)\ge 0{,}8$, suy ra $\alpha \le 0{,}0041$.

**Bài 3.** Lấy 200 câu hỏi, một nửa xảy ra.

- Người A chỉ dùng hai mức 72% và 28%, và tần suất thật ở mỗi nhóm đúng bằng 72% và 28%. Hiệu chuẩn hoàn hảo (sai lệch 0), độ phân giải 0,048, Brier 0,202.
- Người B nói 55% cho mọi việc xảy ra và 45% cho mọi việc không xảy ra. Độ phân giải tối đa 0,25, sai lệch hiệu chuẩn 0,2025, Brier 0,2025.

Người B dễ cải thiện hơn: chỉ cần kéo giãn các con số (đổi 55% thành gần 100%) là Brier về gần 0. Người A đã nói đúng mức với thông tin mình có, muốn tốt hơn phải biết thêm. Phân biệt được là tài sản, hiệu chuẩn là kỹ năng chỉnh thang đo.
