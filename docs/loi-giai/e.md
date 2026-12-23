# Lời giải phần E

## E1

**Bài 1.** Giải $1-0{,}05^{1/n} < 0{,}02$ được $n \ge 149$. Quy tắc số ba cho 150.

**Bài 2.** `audit_upper_bound(50, 2)` cho khoảng 12%. Trên 10.000 nhãn, có thể có tới khoảng 1200 nhãn sai. Mức ảnh hưởng phụ thuộc lỗi là ngẫu nhiên hay có hệ thống. Lỗi có hệ thống (cả một loại câu hỏi bị gán sai) nguy hiểm hơn nhiều, nên cần đọc hai lỗi đã thấy và hỏi chúng có cùng kiểu không.

**Bài 3.** Bốn cách làm cho kiểm tra rẻ đi: chia thành bước nhỏ có đáp án trung gian; bắt đầu ra phải kèm vị trí trong nguồn; thêm trường hợp thử đã biết đáp án; đổi dạng đầu ra từ văn bản sang bảng có cấu trúc. Ước lượng chi phí bằng số phút soát mỗi kết quả, đo trên vài mẫu trước và sau khi đổi cách làm. Nếu cả bốn cách đều không áp dụng được, đó là dấu hiệu việc này thuộc ô "giữ lại".

## E2

**Bài 1.** Một phản ví dụ bằng số là mạnh nhất: nó bác bỏ dứt khoát, sau khi đã kiểm tra lại phép tính. Ba mô hình đồng ý đứng cuối. Ở giữa, một test đã chứng tỏ bắt được lỗi cài sẵn thuộc mức 2, đứng trên trang sách giáo khoa (mức 3). Nếu chưa biết test có bắt được lỗi không thì thứ tự đảo lại.

**Bài 2.** Xem [lời giải hồ sơ](ho-so.md).

**Bài 3.** Với $\rho=0{,}1$, tỉ số lớn nhất ở $k=4$, khoảng 20,9. Với $\rho=0{,}3$, lớn nhất ở $k=3$, khoảng 9,1. Lúc đầu, thêm người làm khả năng "tất cả cùng sai độc lập" giảm rất nhanh nên bằng chứng mạnh lên. Khi $k$ lớn, khả năng "tất cả cùng đúng độc lập" $c^k$ cũng nhỏ đi. Sự nhất trí khi đó chủ yếu đến từ nhánh dùng chung, nơi giá trị chỉ bằng một người.

## E3

**Bài 1.** Sáu hiệu cùng dương: $2/64 = 0{,}031$. Năm dương và một âm có trị tuyệt đối nhỏ nhất: có bốn mẫu dấu cho trung bình cực đoan bằng hoặc hơn (tất cả dương, mẫu quan sát, và hai mẫu đảo dấu), nên $p=4/64=0{,}0625$.

**Bài 2.** Những cách phá hỏng thường gặp: chuyển việc dễ sang phía AI, bỏ cặp có kết quả xấu với lý do "hôm đó mệt", dừng sớm khi thấy kết quả đẹp, làm việc thứ hai trong cặp khi đã học được từ việc thứ nhất. Cách chống lỗi cuối: tung xu cho cả thứ tự.

**Bài 3.** Nếu độ khó của mỗi việc có phân phối chuẩn với độ lệch chuẩn $\sigma$ và người làm luôn đưa việc dễ hơn sang phía AI, độ lệch trung bình là $E|D_1-D_2| = 2\sigma/\sqrt\pi\approx1{,}13\sigma$. Với $\sigma=10$ phút, AI "tiết kiệm" được khoảng 11 phút mỗi việc dù không có tác dụng gì. Ghép cặp trước và để đồng xu quyết định loại bỏ khả năng này.

## E4

**Bài 1.** Phân tích thừa số: chứng cứ đi kèm, nhân lại là biết. Dự báo thời tiết: hậu quả quan sát được, nhưng phải chấm nhiều ngày để biết hiệu chuẩn. Tóm tắt sách: phân rã được từng ý để đối chiếu, nhưng phần bị bỏ sót thì khó thấy. Đề xuất hướng nghiên cứu: hầu như không có tính chất nào trong ngắn hạn. Đây là lý do nó nằm ở ô "giữ lại".

**Bài 2.** Tiêu chí tự chấm: lời đáp phải trả lời **phiên bản mạnh nhất** của lập luận, không phải phiên bản dễ bác. Nếu mức tin không đổi chút nào sau bài tập, kiểm tra lại xem đã thật sự viết phiên bản mạnh nhất chưa.

**Bài 3.** Một thiết kế dùng được: lấy 40 câu hỏi có đáp án chắc chắn ở lĩnh vực mà AI giỏi hơn mình. Ghi ba con số: mình làm riêng, AI làm riêng, và quyết định cuối của mình sau khi xem AI. Mức cơ sở là AI làm riêng. Nếu quyết định cuối thấp hơn AI làm riêng quá ngưỡng đã định thì sự can thiệp nhiều khả năng đang gây hại, và nên chuyển vai trò sang việc khác, như viết đặc tả và thiết kế phép kiểm tra. Viết ngưỡng quyết định trước khi làm: với 40 câu, chênh một hai câu vẫn có thể là nhiễu.
