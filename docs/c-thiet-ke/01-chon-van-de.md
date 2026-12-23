# C1. Chọn vấn đề và đặt câu hỏi

**Câu hỏi của bài.** Điều gì phân biệt một câu hỏi nghiên cứu với một chủ đề, và phần nào của việc chọn câu hỏi không nên giao cho AI?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    1. Viết ba câu hỏi nghiên cứu mình muốn trả lời. Chỉ câu hỏi, không viết phương pháp.
    2. Với mỗi câu, viết: nếu câu trả lời là "có" thì ai sẽ làm khác đi điều gì? Nếu là "không" thì sao?
    3. Gạch bỏ câu nào có cùng một câu trả lời cho cả hai trường hợp.

## Chủ đề, vấn đề, câu hỏi

| Mức | Ví dụ | Đặc điểm |
|---|---|---|
| Chủ đề | Mô hình ngôn ngữ với ngữ cảnh dài | Không có gì để trả lời |
| Vấn đề | Độ chính xác giảm khi thông tin nằm giữa ngữ cảnh | Một điều không ổn, có người quan tâm |
| Câu hỏi | Mức giảm đó do vị trí tuyệt đối hay do số thông tin gây nhiễu xung quanh? | Trả lời được, mỗi câu trả lời dẫn tới hành động khác nhau |

Một câu hỏi tốt chia thế giới thành ít nhất hai khả năng, và **chưa biết** khả năng nào đúng. Nếu đã chắc câu trả lời thì đó là bài trình diễn, không phải nghiên cứu.

## Bốn phép thử cho một câu hỏi

1. **Đáng giá hai chiều.** Kết quả âm tính cũng có ích. Đây là cách bảo vệ tốt nhất trước cám dỗ nắn số liệu, vì người làm không còn sống nhờ một phía của câu trả lời.
2. **Trả lời được với nguồn lực hiện có.** Tính thử: cần bao nhiêu lần chạy, bao nhiêu GPU giờ, bao nhiêu người chấm?
3. **Có điểm tựa riêng.** Dữ liệu, thiết bị, kỹ năng hay trực giác nào khiến mình trả lời câu này tốt hơn người khác?
4. **Nói lại được trong hai câu** cho người ngoài lĩnh vực, và họ hiểu vì sao đáng quan tâm.

## Nguồn của câu hỏi hay

- **Chỗ hai kết quả mâu thuẫn.** Như hai nghiên cứu nội soi ở bài [B4](../b-tu-chu/04-y-lai.md).
- **Giả định ai cũng dùng mà không ai kiểm tra.** Đọc phần Phương pháp của mười bài, tìm câu lặp lại không kèm trích dẫn.
- **Thất bại lặp lại trong thực hành.** Sổ tay nghiên cứu (bài [D1](../d-kiem-chung/01-so-tay-tai-lap.md)) là mỏ câu hỏi.
- **Biến đo không đo đúng thứ cần đo.** Nhiều hướng nghiên cứu mới bắt đầu từ một thước đo mới.

Điểm chung: các nguồn này đều nằm ở chỗ **tiếp xúc trực tiếp** với hiện tượng, dữ liệu và bài báo gốc. Người chỉ đọc bản tóm tắt sẽ không gặp chúng.

## Khi có AI tham gia

**Điều AI làm được.** Trong một so sánh mù với hơn 100 nhà nghiên cứu xử lý ngôn ngữ tự nhiên, ý tưởng do mô hình ngôn ngữ sinh ra được chấm là **mới hơn** ý tưởng của chuyên gia, và kém hơn đôi chút về tính khả thi. Cùng nghiên cứu ghi nhận mô hình thiếu đa dạng khi sinh nhiều ý và tự đánh giá kém ([Si và cộng sự, 2024](https://arxiv.org/abs/2409.04109)). Lưu ý: đây là điểm chấm ý tưởng trên giấy, chưa phải kết quả sau khi thực hiện.

**Điều cần giữ lại.** Tiêu chuẩn thế nào là đáng làm. Khi mọi phòng thí nghiệm hỏi cùng vài mô hình "nên nghiên cứu gì", câu trả lời sẽ gần nhau, và lợi thế của người làm khác đi tăng lên.

Quy trình đề nghị:

1. Tự viết ít nhất năm câu hỏi, không có AI.
2. Nhờ AI sinh thêm mười câu, yêu cầu mỗi câu xuất phát từ một giả định khác nhau.
3. Nhờ AI tìm công trình đã trả lời từng câu. Kiểm tra từng nguồn (bài [C2](02-doc-tai-lieu.md)).
4. **Tự chọn**, viết lý do bằng tay trong ba câu. Nếu lý do nghe giống lời AI, viết lại.

## Từ câu hỏi đến giả thuyết

Dùng khung sau, viết đủ năm dòng:

```text
Câu hỏi:        Mức giảm độ chính xác ở giữa ngữ cảnh do vị trí hay do số thông tin nhiễu?
Giả thuyết A:   Do vị trí. Giữ nguyên số nhiễu, đổi vị trí thì độ chính xác đổi.
Giả thuyết B:   Do nhiễu. Giữ nguyên vị trí, đổi số nhiễu thì độ chính xác đổi.
Phân biệt bởi:  Thí nghiệm 2 yếu tố, vị trí x số nhiễu.
Sẽ bỏ hướng này nếu: cả hai hiệu ứng đều nhỏ hơn 1 điểm.
```

Dòng cuối cùng, **điều kiện dừng**, phải viết trước khi có kết quả. Sau khi đã bỏ ba tháng vào một hướng thì không ai còn khách quan để viết nó.

## Hiểu sai thường gặp

- **"Chưa ai làm nên đáng làm."** Có thể chưa ai làm vì không ai cần, hoặc vì đã có người thử, thất bại và không công bố.
- **"Đọc hết tài liệu rồi mới đặt câu hỏi."** Đọc để trả lời câu hỏi tạm hiệu quả hơn đọc để chờ câu hỏi.
- **"Câu hỏi hay là câu hỏi lớn."** Câu hỏi hay là mảnh nhỏ nhất của câu hỏi lớn mà mình trả lời dứt khoát được.

## Việc mang về

Chọn một trong ba câu hỏi còn lại sau phần khởi động. Viết đủ khung năm dòng, gồm cả điều kiện dừng. Đưa cho một **người thật** đọc và hỏi: nếu câu trả lời là "không" thì còn thú vị không?

## Bài tập

1. **(Dễ)** Chuyển ba chủ đề thành câu hỏi: "RAG cho tiếng Việt", "AI trong giáo dục", "nén mô hình".
2. **(Trung bình)** Lấy một bài báo gần đây trong lĩnh vực. Viết lại câu hỏi mà nó thật sự trả lời, dựa trên bảng kết quả, không dựa trên phần giới thiệu. Hai câu hỏi có giống nhau không?
3. **(Khó)** Nhờ AI sinh 20 câu hỏi nghiên cứu về một chủ đề, ở hai phiên khác nhau. Gom nhóm và đếm số ý khác nhau thật sự. So với danh sách của mình và của một đồng nghiệp.

[Lời giải phần C](../loi-giai/c.md)
