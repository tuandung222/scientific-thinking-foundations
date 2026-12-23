# C5. Lực thống kê và các lối rẽ phân tích

**Câu hỏi của bài.** Vì sao một nhà nghiên cứu trung thực, dùng đúng công thức, vẫn có thể công bố phần lớn là kết quả sai?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Dữ liệu là nhiễu thuần túy. Được phép: chọn một trong ba biến kết quả, bỏ hoặc giữ điểm ngoại lai, thu thêm mẫu nếu chưa có ý nghĩa. Xác suất tìm được $p<0{,}05$ là bao nhiêu?
    2. Hiệu ứng thật là 0,2 độ lệch chuẩn, mỗi nhóm 20 người, và kết quả **có** ý nghĩa thống kê. Hiệu ứng ước lượng được sẽ khoảng bao nhiêu?

## Các lối rẽ

Mỗi phân tích có hàng chục quyết định hợp lý: bỏ ngoại lai thế nào, lấy biến nào, dừng thu mẫu khi nào. Nếu quyết định **sau khi nhìn dữ liệu**, mức sai lầm 5% không còn giữ được.

!!! theorem "Mệnh đề C5.1 (nhiều phép thử)"
    Thực hiện $k$ phép thử độc lập ở mức $\alpha$ khi không có hiệu ứng nào. Xác suất có ít nhất một kết quả dương tính là $1-(1-\alpha)^k$. Kể cả khi các phép thử phụ thuộc nhau, xác suất này không vượt quá $k\alpha$.

??? proof "Chứng minh"
    Mỗi phép thử âm tính với xác suất $1-\alpha$. Độc lập nên cả $k$ phép cùng âm tính với xác suất $(1-\alpha)^k$. Lấy phần bù. Vế thứ hai là bất đẳng thức hợp: xác suất của một hợp không vượt quá tổng các xác suất.

Với $\alpha=5\%$, mười bốn phép thử đã đủ để vượt 50%. Trong thực tế các lối rẽ phụ thuộc nhau, nên cần mô phỏng:

![Tỉ lệ dương tính giả tăng từ 5% lên khoảng 31% khi thêm dần ba lựa chọn](../assets/c5-loi-re.svg)

*Mô phỏng 40.000 nghiên cứu trên nhiễu, mỗi nhóm 20 người, có thể thêm 10 người. Hàm `flexible_analysis`.*

Ba lựa chọn, mỗi cái nghe đều hợp lý, đẩy tỉ lệ sai từ 5% lên khoảng 31%. [Simmons, Nelson và Simonsohn (2011)](https://doi.org/10.1177/0956797611417632) là bài đã làm cả lĩnh vực tâm lý học nhìn lại điều này.

Điểm tinh tế hơn: không cần thử nhiều lần mới mắc lỗi. Chỉ phân tích **một** lần, nhưng nếu dữ liệu khác đi thì đã chọn cách phân tích khác, thì xác suất sai cũng tăng. Đây là ý của [Gelman và Loken (2014)](https://doi.org/10.1511/2014.111.460), và là lý do người trung thực vẫn mắc.

Sự lựa chọn cũng khác nhau giữa các chuyên gia. 29 nhóm phân tích cùng một bộ dữ liệu cho cùng một câu hỏi: 20 nhóm thấy hiệu ứng dương có ý nghĩa, 9 nhóm không, và tỉ số chênh ước lượng chạy từ 0,89 đến 2,93 ([Silberzahn và cộng sự, 2018](https://doi.org/10.1177/2515245917747646)).

## Lực thấp và hiệu ứng bị thổi phồng

**Lực thống kê** là xác suất phát hiện hiệu ứng khi nó có thật. Lực thấp gây hai hậu quả. Hậu quả đầu ai cũng biết: bỏ sót. Hậu quả sau nguy hiểm hơn.

!!! theorem "Mệnh đề C5.2 (kết quả có ý nghĩa luôn vượt ngưỡng)"
    Ước lượng $\hat\delta$ chỉ được báo cáo khi $|\hat\delta| > c$. Khi đó trung bình độ lớn của các ước lượng được báo cáo lớn hơn $c$. Nếu hiệu ứng thật $\delta$ thỏa $0<|\delta|<c$ thì chúng thổi phồng hiệu ứng ít nhất $c/|\delta|$ lần về trung bình.

??? proof "Chứng minh"
    Mọi giá trị được báo cáo đều có $|\hat\delta|>c$, nên trung bình có điều kiện $E\big[|\hat\delta| \,\big|\, |\hat\delta|>c\big] > c$. Chia cho $|\delta|$.

Với 20 người mỗi nhóm, ngưỡng $c$ vào khoảng 0,64 độ lệch chuẩn. Nếu hiệu ứng thật là 0,2 thì **mọi** kết quả có ý nghĩa đều thổi phồng ít nhất cỡ ba lần. Mô phỏng cho:

| Hiệu ứng thật | Mỗi nhóm | Lực | Thổi phồng trung bình | Sai dấu |
|---|---|---|---|---|
| 0,2 | 20 | 10% | 3,8 lần | 4,5% |
| 0,5 | 20 | 34% | 1,7 lần | 0,1% |
| 0,5 | 64 | 80% | 1,1 lần | 0% |

![Mức thổi phồng giảm dần về 1 khi lực thống kê tăng](../assets/c5-thoi-phong.svg)

Hai đại lượng ở hai cột cuối được [Gelman và Carlin (2014)](https://doi.org/10.1177/1745691614551642) gọi là sai số loại M và loại S. Vì thế câu "mẫu nhỏ mà vẫn có ý nghĩa thì hiệu ứng chắc phải lớn" là **ngược**: mẫu nhỏ mà có ý nghĩa thì con số ước lượng càng đáng ngờ.

## Đăng ký trước

Cách chữa trực tiếp cho lối rẽ là viết kế hoạch **trước khi thấy kết quả**. Nó tách hai việc đều cần thiết: khám phá (sinh giả thuyết) và kiểm định (thử giả thuyết) ([Nosek và cộng sự, 2018](https://doi.org/10.1073/pnas.1708274114)). Trình bày giả thuyết nghĩ ra sau như thể có từ trước được gọi là HARKing ([Kerr, 1998](https://doi.org/10.1207/s15327957pspr0203_4)).

Bản đăng ký trước tối thiểu, đủ dùng cho một thí nghiệm học máy:

1. Tuyên bố chính, một câu, kèm độ lớn hiệu ứng đáng quan tâm.
2. Biến đo chính. **Một** biến.
3. Số seed, số mẫu, quy tắc dừng.
4. Quy tắc loại dữ liệu.
5. So sánh chính và cách tính độ bất định.
6. Kết quả nào sẽ khiến kết luận là "không".

Lưu vào Git. Dấu thời gian của commit là đủ cho mục đích tự kỷ luật. [Biểu mẫu](../thuc-hanh/bieu-mau.md) có sẵn để chép.

Lệch khỏi kế hoạch **không sai**. Lệch mà không nói mới sai.

## Khi có AI tham gia

Chi phí của một lối rẽ mới giảm gần về 0. Câu lệnh "thử vài cách phân tích xem cách nào ra kết quả rõ nhất" là một cỗ máy sinh dương tính giả, dù người ra lệnh không có ý gian.

- Đưa kế hoạch đã đăng ký cho AI và yêu cầu thực hiện **đúng** kế hoạch, báo mọi chỗ phải lệch.
- Yêu cầu AI ghi lại **mọi** phân tích đã chạy, kể cả phân tích bị bỏ.
- Nếu thật sự muốn thử nhiều cách, hãy báo cáo tất cả. [Đường cong đặc tả](https://doi.org/10.1038/s41562-020-0912-z) là một cách trình bày: vẽ kết quả của mọi lối phân tích hợp lý cạnh nhau.

## Hiểu sai thường gặp

- **"$p = 0{,}03$ nghĩa là 97% giả thuyết đúng."** Không. Xem bảng tỉ lệ nền ở bài [A3](../a-nen-tang/03-cap-nhat-hieu-chuan.md).
- **"$p > 0{,}05$ nghĩa là không có hiệu ứng."** Với lực 10%, chín phần mười số hiệu ứng thật cho ra $p > 0{,}05$.
- **"Tính lực sau khi có kết quả, dùng hiệu ứng vừa đo."** Hiệu ứng vừa đo đã bị thổi phồng. Dùng hiệu ứng nhỏ nhất đáng quan tâm.

## Việc mang về

Viết bản đăng ký trước sáu dòng cho thí nghiệm kế tiếp và commit nó trước khi chạy.

## Bài tập

1. **(Dễ)** Một bài báo cáo 12 phép so sánh độc lập, một cái có $p=0{,}04$. Xác suất thấy ít nhất một cái như thế hoặc nhỏ hơn khi mọi hiệu ứng bằng 0?
2. **(Trung bình)** Dùng `two_sample_power` tìm cỡ mẫu mỗi nhóm để đạt lực 80% với $d=0{,}3$. Nếu chỉ thu được 50 mỗi nhóm thì nên làm gì?
3. **(Khó)** Thêm một lối rẽ thứ tư vào `flexible_analysis`: được chia dữ liệu theo một biến nhị phân ngẫu nhiên và báo cáo nhóm con. Tỉ lệ dương tính giả mới là bao nhiêu? Đoán trước khi chạy.

[Lời giải phần C](../loi-giai/c.md)
