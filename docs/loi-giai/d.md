# Lời giải phần D

## D1

**Bài 1.** "Tăng 1,2% (min 0,3, max 2,4)" là kết quả. "Có thể do warmup dài đã bù" là diễn giải. Phải tách vì diễn giải có thể sai trong khi kết quả vẫn đúng, và sáu tháng sau cần biết phần nào được đo.

**Bài 2.** Những bước tay hay lộ ra: đổi tên cột trong bảng tính, xóa một dòng "lỗi", chỉnh trục hình, chép số từ log. Mỗi bước như vậy là một chỗ kết quả có thể khác đi mà không ai biết.

**Bài 3.** Danh sách nên có: cách xử lý giá trị thiếu, cách xử lý trùng lặp, kiểu nối bảng (nối trong làm mất dòng), múi giờ và định dạng ngày, ngưỡng cắt, cách làm tròn, hành vi khi gặp lỗi. Quyết định dễ đổi kết luận nhất thường là bước làm **thay đổi số dòng**.

## D2

**Bài 1.** $9/(9+3)=75\%$.

**Bài 2.** Xem [lời giải hồ sơ](ho-so.md).

**Bài 3.** Mỗi vòng riêng lẻ đúng quy trình, nhưng tập test đã được dùng để **quyết định có làm tiếp hay không**. Sau 15 vòng, con số cuối là giá trị tốt nhất của 15 lần đo. Mức lạc quan tăng theo số vòng và giảm theo cỡ tập test. Mô phỏng 15 biến thể có độ chính xác thật đều bằng 80% và sai số độc lập với nhau: điểm báo cáo cao hơn thật khoảng 4,8 điểm với 200 mẫu test, 2,2 điểm với 1000 mẫu, 1,0 điểm với 5000 mẫu. Thực tế các biến thể thường sai cùng chỗ, nên mức lạc quan nhỏ hơn. Cách sửa: dùng tập validation cho 15 vòng, mở tập test một lần.

## D3

**Bài 1.** "Dữ liệu phù hợp với việc không có cải thiện và cũng phù hợp với cải thiện tới khoảng 3 điểm. Thí nghiệm này chưa đủ để kết luận có hay không có cải thiện đáng quan tâm (1 điểm)." Hai câu sai thường gặp: "không có cải thiện" và "có xu hướng cải thiện".

**Bài 2.** Tiêu chí: nếu một người ngoài không đoán được lời giải thích nào đi với kết quả thật thì lời giải thích không mang thông tin về dữ liệu.

**Bài 3.** Với nhiễu chuẩn tắc và lỗi làm lệch $\pm3$, gỡ lỗi chỉ khi kết quả âm cho trung bình khoảng $+0{,}30$ độ lệch chuẩn. Gỡ lỗi đối xứng cho trung bình 0. Không có hiệu ứng thật nào, không ai gian dối, vẫn ra một "hiệu ứng" dương. Con số thay đổi theo độ lớn của lỗi giả định, còn dấu thì không.

## D4

**Bài 1.** "Trên bộ dữ liệu X, mô hình có mô-đun đạt cao hơn baseline 0,8 điểm (trung bình 3 seed, các giá trị là ...). Phương pháp chưa được kiểm tra trên bộ dữ liệu khác. Một giả thuyết là mô-đun giúp nắm bắt thông tin ngữ nghĩa, điều này cần thí nghiệm riêng để kiểm tra."

**Bài 2.** Khi so hai danh sách, chú ý loại vấn đề. AI hay mạnh ở việc liệt kê đầy đủ các mục chuẩn (thiếu ablation, thiếu seed). Người làm trong lĩnh vực hay thấy được vấn đề về **ý nghĩa** (baseline này không ai còn dùng, bộ dữ liệu này có lỗi đã biết). Đây là một nhận định cần tự kiểm tra trên bảng của mình, không phải kết luận đã được chứng minh.

**Bài 3.** Chỉ lấy những thay đổi làm khẳng định mạnh lên hoặc yếu đi, rồi tính tỉ lệ mạnh lên. Nếu việc viết lại là trung tính, tỉ lệ này phải gần 50%. Với 10 thay đổi, phải có từ 9 cái cùng hướng mới khó giải thích bằng ngẫu nhiên.
