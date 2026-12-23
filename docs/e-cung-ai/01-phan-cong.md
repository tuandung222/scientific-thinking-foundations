# E1. Phân công giữa người và AI

**Câu hỏi của bài.** Việc nào nên giao, việc nào nên giữ, và dựa vào tiêu chí nào thay vì cảm tính?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Liệt kê mười việc trong một dự án nghiên cứu. Đánh dấu việc mình đang giao cho AI.
    2. Với mỗi việc đã giao: nếu kết quả sai, mất bao lâu mới phát hiện? Ai phát hiện?
    3. Soát 30 kết quả của AI và không thấy lỗi nào. Tỉ lệ lỗi thật có thể cao tới bao nhiêu?

## Hai câu hỏi quyết định

Câu hỏi quen thuộc là "AI làm việc này có giỏi không?". Câu trả lời thay đổi theo tháng, và đường biên giữa chỗ giỏi với chỗ kém khó nhìn thấy ([Dell'Acqua và cộng sự, 2026](https://doi.org/10.1287/orsc.2025.21838)). Hai câu hỏi sau bền hơn:

1. **Kiểm tra kết quả có rẻ hơn tự làm không?**
2. **Kỹ năng này có cần để giám sát hoặc để phát triển không?**

| | Không cần giữ kỹ năng | Cần giữ kỹ năng |
|---|---|---|
| **Kiểm tra rẻ** | Giao hẳn. Ví dụ: chuyển định dạng, viết code vẽ hình, tìm lỗi cú pháp | Tự làm trước, AI đối chiếu sau. Ví dụ: bài tập chứng minh, gỡ lỗi |
| **Kiểm tra đắt** | Giao theo mẻ nhỏ, soát mẫu ngẫu nhiên. Ví dụ: gán nhãn dữ liệu, sàng lọc tài liệu | **Giữ lại.** AI chỉ phản biện. Ví dụ: chọn câu hỏi, chọn thiết kế, diễn giải kết quả |

Ô nguy hiểm nhất là góc dưới bên phải, vì kết quả AI đưa ra ở đó trông hợp lý như mọi nơi khác, và lỗi chỉ lộ sau nhiều tháng.

Bảng này phụ thuộc vào **người**. Viết kiểm định thống kê thuộc hàng "kiểm tra rẻ" với người thạo thống kê và hàng "kiểm tra đắt" với người mới. Người mới cần giao ít hơn, dù họ là người muốn giao nhiều nhất.

## Bản đồ công việc nghiên cứu

| Khâu | Phần của người | Phần giao được | Bằng chứng đã kiểm tra |
|---|---|---|---|
| Chọn câu hỏi | Tiêu chuẩn, quyết định | Mở rộng danh sách, tìm phản ví dụ | Lý do viết tay |
| Đọc tài liệu | Lượt 2 và lượt 3 với bài chính | Tìm kiếm, giải thích ký hiệu | Bảng tuyên bố, số trang |
| Giả thuyết | Bảng dự đoán | Thêm giả thuyết thay thế | Bảng có trước kết quả |
| Thiết kế | Biến đo chính, đối chứng, điều kiện dừng | Tính cỡ mẫu, soát kế hoạch | Bản đăng ký trước |
| Code | Đặc tả, test quan trọng | Viết code, viết test phụ | Test bắt được lỗi cài sẵn |
| Phân tích | Diễn giải | Chạy đúng kế hoạch, vẽ hình | Log của mọi phân tích |
| Viết | Tuyên bố, lập luận, giới hạn | Sửa câu, định dạng | So bản trước và bản sau |

Cột cuối là phần hay bị bỏ. Mỗi việc đã giao phải để lại một **dấu vết kiểm tra**. Không có dấu vết thì coi như chưa kiểm tra.

## Soát bao nhiêu là đủ

!!! theorem "Mệnh đề E1.1 (quy tắc số ba)"
    Soát $n$ kết quả lấy ngẫu nhiên và không thấy lỗi nào. Cận trên tin cậy 95% cho tỉ lệ lỗi thật là $1-0{,}05^{1/n}$, và con số này nhỏ hơn $3/n$.

??? proof "Chứng minh"
    Nếu tỉ lệ lỗi là $p$, xác suất không thấy lỗi nào là $(1-p)^n$. Cận trên là giá trị $p$ lớn nhất còn cho xác suất ít nhất 0,05, tức $(1-p)^n = 0{,}05$, suy ra $p=1-0{,}05^{1/n}$.

    Vì $p \le -\ln(1-p)$, ta có $p \le -\ln(0{,}05)/n \approx 2{,}996/n < 3/n$.

| Đã soát, không thấy lỗi | Tỉ lệ lỗi thật có thể cao tới |
|---|---|
| 20 | 13,9% |
| 30 | 9,5% |
| 60 | 4,9% |
| 100 | 3,0% |
| 300 | 1,0% |

Soát 30 kết quả sạch vẫn chưa loại trừ được tỉ lệ lỗi gần 10%. Hai điều kiện để mệnh đề dùng được: mẫu phải **ngẫu nhiên** (soát những kết quả trông đáng ngờ thì phải tính khác), và người soát phải **bắt được lỗi khi gặp**. Kiểm tra điều kiện thứ hai bằng cách trộn vài lỗi cài sẵn vào mẫu.

## Đặc tả trước khi giao

Chất lượng việc giao phụ thuộc vào đặc tả, và viết đặc tả buộc người giao phải hiểu việc.

```text
Mục tiêu:           (một câu)
Đầu vào, đầu ra:    (kiểu, định dạng, một ví dụ)
Không được làm:     (không điền giá trị thiếu, không đổi tập test, không thêm dữ liệu)
Tiêu chí chấp nhận: (test nào phải qua, đối chiếu với con số nào)
Khi không chắc:     dừng và hỏi, liệt kê giả định
```

Không viết được dòng **tiêu chí chấp nhận** thì chưa nên giao. Khi đó việc cần làm là nghĩ thêm, không phải ra lệnh thêm.

## Hiểu sai thường gặp

- **"Giao hết rồi soát lại cho nhanh."** Với việc kiểm tra đắt, soát kỹ tốn hơn tự làm. Thực tế hay xảy ra là soát qua loa.
- **"Kỹ năng ra lệnh cho AI thay thế kỹ năng chuyên môn."** Đặc tả và tiêu chí chấp nhận chính là kỹ năng chuyên môn.
- **"Người có kinh nghiệm thì giao gì cũng được."** Ở việc nằm ngoài khả năng của AI, các nhà tư vấn trong thí nghiệm nêu trên làm kém hơn khi có nó.

## Việc mang về

Xếp mười việc ở phần khởi động vào bảng bốn ô. Với mỗi việc ở ô "giữ lại" mà mình đang giao, viết một câu: tuần tới sẽ làm khác thế nào.

## Bài tập

1. **(Dễ)** Cần khẳng định tỉ lệ lỗi dưới 2% với độ tin cậy 95%. Phải soát bao nhiêu kết quả sạch?
2. **(Trung bình)** Soát 50 nhãn do AI gán, thấy 2 lỗi. Dùng `audit_upper_bound` tính cận trên. Bộ dữ liệu có 10.000 nhãn: con số này nói gì về việc huấn luyện?
3. **(Khó)** Chọn một việc của mình ở hàng "kiểm tra đắt". Thiết kế một cách làm cho kiểm tra **rẻ đi** (phân rã, thêm ràng buộc, thêm test, yêu cầu chứng cứ). Ước lượng chi phí trước và sau.

[Lời giải phần E](../loi-giai/e.md)
