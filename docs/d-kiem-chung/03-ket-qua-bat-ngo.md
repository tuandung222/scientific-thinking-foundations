# D3. Kết quả bất ngờ và kết quả âm tính

**Câu hỏi của bài.** Khi kết quả đẹp hơn mong đợi, hoặc không ra gì cả, bước tiếp theo là gì?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Nhớ lại lần gần nhất có kết quả **tốt hơn** mong đợi. Đã bỏ bao nhiêu thời gian tìm lỗi? So với lần kết quả **tệ hơn** mong đợi.
    2. Thí nghiệm không thấy hiệu ứng. Viết hai câu kết luận khác nhau có thể rút ra, và điều kiện để dùng từng câu.

## Hoài nghi không đối xứng

Câu trả lời thường gặp cho dự đoán số 1: tìm lỗi rất kỹ khi kết quả xấu, dừng ngay khi kết quả đẹp. Feynman mô tả đúng hiện tượng này trong lịch sử đo điện tích electron. Giá trị của Millikan hơi lệch vì dùng sai độ nhớt của không khí. Các phép đo sau đó nhích dần về giá trị đúng thay vì nhảy thẳng tới: khi ra số xa Millikan, người đo tìm lý do để loại; khi ra số gần, họ không tìm kỹ bằng ([Feynman, 1974](https://calteches.library.caltech.edu/51/2/CargoCult.htm)).

Hậu quả thống kê: nếu chỉ gỡ lỗi khi kết quả xấu thì những lỗi **có lợi** sống sót. Tập kết quả cuối cùng bị lệch về phía mong đợi dù không ai gian dối.

**Quy tắc đối xứng:** quyết định danh sách kiểm tra trước, và áp dụng y hệt cho kết quả đẹp lẫn kết quả xấu.

## Hai câu chuyện

**Tia N, 1903 đến 1904.** Blondlot công bố một loại tia mới, nhận ra bằng thay đổi độ sáng rất nhỏ quan sát bằng mắt. Khoảng 120 nhà khoa học khác cũng cho là thấy nó. Nhà vật lý R. W. Wood đến thăm phòng thí nghiệm, lặng lẽ tháo lăng kính, bộ phận không thể thiếu, trong bóng tối. Những người làm thí nghiệm vẫn đọc ra các phép đo như cũ ([N-ray](https://en.wikipedia.org/wiki/N-ray); [Wood, 1904](https://doi.org/10.1038/070530a0)). Bài học: phép đo không mù thì người đo thấy điều họ mong thấy.

**Neutrino nhanh hơn ánh sáng, 2011 đến 2012.** Nhóm OPERA thấy neutrino đến sớm khoảng 60 nano giây. Họ tự kiểm tra nhiều tháng, rồi công bố kèm lời mời cộng đồng **tìm lỗi**. Đầu 2012 họ tìm ra một đầu nối cáp quang bị lỏng và một đồng hồ chạy lệch. Bài báo chính thức báo cáo độ lệch $6{,}5 \pm 7{,}4$ nano giây (sai số thống kê), phù hợp với tốc độ ánh sáng ([OPERA, 2012](https://doi.org/10.1007/JHEP10(2012)093); [tóm lược sự kiện](https://en.wikipedia.org/wiki/2011_OPERA_faster-than-light_neutrino_anomaly)). Bài học: cách xử lý một kết quả sai có thể là khoa học tốt.

Điểm khác nhau giữa hai câu chuyện không nằm ở chỗ ai sai. Cả hai đều sai. Khác nhau ở chỗ ai **chủ động tạo điều kiện để mình bị chứng minh là sai**.

## Thứ tự kiểm tra một kết quả đẹp

Từ rẻ đến đắt:

1. **Nhìn dữ liệu thô.** Mở 20 mẫu, đọc từng mẫu, gồm cả mẫu đúng và mẫu sai.
2. **Đối chứng âm.** Xáo trộn nhãn, thay đầu vào bằng nhiễu. Hiệu ứng phải biến mất.
3. **Cỡ hiệu ứng có hợp lý không?** So với các kết quả đã biết. Cải tiến 15 điểm ở nơi mọi người được 1 điểm thường là lỗi.
4. **Viết lại phần đo từ đầu**, độc lập với code cũ, tốt nhất do người khác viết.
5. **Đổi điều kiện:** seed khác, cách chia khác, bộ dữ liệu khác.
6. **Nhờ người muốn thấy mình sai** xem xét.

## Kết quả âm tính

Không thấy hiệu ứng có thể vì ba lý do rất khác nhau:

| Trường hợp | Dấu hiệu | Được phép viết |
|---|---|---|
| Phép đo không nhạy | Đối chứng dương cũng không thấy | "Thí nghiệm này không trả lời được câu hỏi" |
| Lực thấp | Khoảng tin cậy rộng, chứa cả hiệu ứng lớn | "Chưa loại trừ được hiệu ứng tới mức X" |
| Hiệu ứng thật sự nhỏ | Khoảng tin cậy hẹp quanh 0 | "Nếu có hiệu ứng thì nhỏ hơn X, dưới mức đáng quan tâm" |

Chỉ hàng thứ ba là một kết quả âm tính có giá trị, và nó đáng được viết ra. Muốn tới được đó cần định trước **mức đáng quan tâm** và đủ mẫu ([Lakens, 2022](https://doi.org/10.1525/collabra.33267)).

## Phân tích thất bại trước khi bắt đầu

Một bài tập làm trước khi bắt đầu đề tài (tiếng Anh gọi là *pre-mortem*): tưởng tượng một năm sau, đề tài đã thất bại hoàn toàn. Mỗi người viết riêng, trong 10 phút, lý do nó thất bại. Sau đó gộp lại và hỏi: lý do nào kiểm tra được **trong tuần này**?

Bài tập này hữu ích vì việc nói ra điểm yếu trở thành nhiệm vụ, không còn bị coi là thiếu ủng hộ đề tài.

## Khi có AI tham gia

- **AI rất giỏi tạo lời giải thích sau khi có kết quả.** Đưa kết quả A, nó giải thích A. Đưa kết quả ngược lại, nó giải thích cái ngược lại. Phép thử: trong hai phiên riêng, đưa kết quả thật và kết quả đảo dấu, rồi so độ thuyết phục. Nếu cả hai đều thuyết phục, lời giải thích không có giá trị bằng chứng.
- **Dùng AI làm phía đối lập.** "Giả sử kết quả này là do lỗi. Liệt kê 10 lỗi có thể, xếp theo xác suất, kèm lệnh kiểm tra từng cái." Đây là việc AI làm tốt, và mỗi mục đều kiểm tra được.
- **Lý do mà mô hình nêu ra chưa chắc là lý do thật.** Khi mô hình đi đến đáp án nhờ một gợi ý cài sẵn, phần suy luận nó viết ra thường không nhắc đến gợi ý đó ([Turpin và cộng sự, 2023](https://arxiv.org/abs/2305.04388); [Chen và cộng sự, 2025](https://arxiv.org/abs/2505.05410)).

## Hiểu sai thường gặp

- **"Kết quả lặp lại được với cùng code nên đúng."** Lỗi cũng lặp lại được.
- **"Kết quả âm tính không đăng được."** Kết quả âm tính có lực cao, trả lời một câu hỏi đáng giá hai chiều, đăng được. Kết quả âm tính mơ hồ thì không.
- **"Nghi ngờ kết quả đẹp là thiếu tự tin."** Đó là cách rẻ nhất để không phải rút bài.

## Việc mang về

Viết danh sách kiểm tra gồm 6 đến 8 mục cho loại thí nghiệm mình hay làm. Từ nay chạy trọn danh sách cho **mọi** kết quả sẽ được đưa vào báo cáo.

## Bài tập

1. **(Dễ)** Khoảng tin cậy 95% của chênh lệch là $[-0{,}2; 3{,}1]$ điểm. Mức đáng quan tâm là 1 điểm. Viết kết luận đúng mức.
2. **(Trung bình)** Làm phép thử đảo dấu với AI trên một kết quả của mình. Ghi lại hai lời giải thích.
3. **(Khó)** Mô phỏng: 1000 thí nghiệm có hiệu ứng thật bằng 0, 20% bị một lỗi làm kết quả lệch ngẫu nhiên lên hoặc xuống. Người làm chỉ gỡ lỗi khi kết quả âm. Trung bình của kết quả cuối cùng là bao nhiêu? So với khi gỡ lỗi đối xứng.

[Lời giải phần D](../loi-giai/d.md)
