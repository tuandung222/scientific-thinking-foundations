# D1. Sổ tay nghiên cứu và khả năng tái lập

**Câu hỏi của bài.** Sáu tháng sau, làm sao biết con số trong Bảng 2 đến từ đâu và vì sao đã chọn cách làm đó?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    1. Chọn một con số trong báo cáo hoặc bài viết cách đây ít nhất một tháng. Thử tạo lại nó từ đầu. Bấm giờ.
    2. Nếu tạo lại được, con số có giống hệt không? Nếu không, chênh bao nhiêu?

## Ba mức của "làm lại"

| Mức | Cùng dữ liệu | Cùng code | Câu hỏi trả lời |
|---|---|---|---|
| Tái tạo tính toán | Có | Có | Con số có đúng là từ code này không? |
| Kiểm tra độ vững | Có | Khác | Kết luận có phụ thuộc vào lựa chọn phân tích không? |
| Tái lập | Dữ liệu mới | Cùng quy trình | Hiện tượng có thật không? |

Tái tạo tính toán là chuẩn tối thiểu, cần có trước khi bàn đến hai mức sau ([Peng, 2011](https://doi.org/10.1126/science.1213847)). Mức thứ ba khó hơn nhiều: khi 100 nghiên cứu tâm lý học được làm lại, khoảng một phần ba đến một nửa cho kết quả giống bản gốc, tùy tiêu chí ([Open Science Collaboration, 2015](https://doi.org/10.1126/science.aac4716)).

## Sổ tay ghi điều gì

Code và log đã được máy lưu. Sổ tay ghi thứ máy **không** biết: vì sao.

```text
2027-01-12  Thí nghiệm 014
Câu hỏi:       Bỏ lớp chuẩn hóa có làm loss tăng không?
Dự đoán:       Tăng hơn 5% (tin 80%)
Thiết lập:     commit 3fa91c2, configs/014.yaml, seed 0-4
Kết quả:       Tăng 1,2% (min 0,3, max 2,4). Dự đoán SAI.
Diễn giải:     Có thể do warmup dài đã bù. Chưa kiểm tra.
Quyết định:    Chạy 015, bỏ warmup. Chưa kết luận gì về vai trò của chuẩn hóa.
AI đã làm:     Viết script vẽ hình. Đã đối chiếu tay 3 điểm với log.
```

Ba dòng dễ bị bỏ nhất cũng là ba dòng có giá trị nhất: **dự đoán**, **diễn giải tách khỏi kết quả**, và **AI đã làm gì**.

Quy tắc:

1. Ghi trong ngày. Trí nhớ sửa lại lý do cho khớp với kết quả.
2. Không xóa. Sai thì gạch và ghi thêm.
3. Ghi cả thí nghiệm hỏng. Đó là phần không có ở bất cứ bài báo nào.

## Điều kiện để tái tạo được

- Mỗi hình và bảng trong bài có **một lệnh** tạo ra nó.
- Môi trường khóa phiên bản (`uv.lock` hoặc tương đương).
- Cấu hình nằm trong tệp, không nằm trong trí nhớ hay lịch sử dòng lệnh.
- Dữ liệu thô chỉ đọc. Mọi biến đổi nằm trong code.
- Seed được ghi lại, và kết quả chính được báo cáo trên nhiều seed.
- Con số trong bài lấy từ tệp kết quả, không gõ tay.

Repo này theo cùng quy tắc: mỗi mệnh đề đánh số có một test, và các con số trong bảng tính được từ `src/scithink`.

**Phép thử cuối cùng:** đưa repo cho một người khác, hoặc cho chính mình trên một máy sạch, chỉ kèm README. Đo thời gian đến con số đầu tiên.

## Khi có AI tham gia

Làm việc cùng AI tạo ra một dạng mất dấu mới: quyết định được đưa ra trong một phiên trò chuyện rồi biến mất.

- **Lưu quyết định, không lưu cả cuộc trò chuyện.** Sau mỗi phiên, viết hai câu: đã quyết định gì, vì lý do nào. Tự viết, không nhờ AI tóm tắt.
- **Ghi mô hình, ngày, và phạm vi.** Cùng một câu lệnh sau vài tháng có thể cho kết quả khác. Phân tích phụ thuộc đầu ra của mô hình ngôn ngữ phải lưu nguyên văn đầu ra.
- **Không merge code mà mình không giải thích được.** Phép thử: chỉ vào một dòng bất kỳ và nói vì sao cần nó.
- **Chú ý các giá trị mặc định thầm lặng.** Code do AI viết hay tự thêm bước điền giá trị thiếu, cắt ngoại lai, hoặc bắt lỗi rồi bỏ qua. Mỗi bước như thế là một lối rẽ ở bài [C5](../c-thiet-ke/05-luc-thong-ke.md).

## Hiểu sai thường gặp

- **"Có Git là có sổ tay."** Git ghi thay đổi. Sổ tay ghi lý do.
- **"Cố định seed là tái lập được."** Cố định seed giúp tái tạo con số. Nó không cho biết kết luận có đứng vững với seed khác không.
- **"Ghi chép làm chậm."** Kiểm tra lại bằng kết quả phần khởi động: đã mất bao lâu để tạo lại một con số?

## Việc mang về

Tạo tệp `so-tay.md` cho đề tài đang làm. Ghi mục đầu tiên theo mẫu ở trên, cho thí nghiệm sẽ chạy **ngày mai**, gồm cả dự đoán.

## Bài tập

1. **(Dễ)** Tìm trong mẫu sổ tay ở trên câu nào là kết quả, câu nào là diễn giải. Vì sao phải tách?
2. **(Trung bình)** Lấy một hình trong bài viết của mình. Viết một lệnh duy nhất tạo lại hình từ dữ liệu thô. Liệt kê những bước từng làm bằng tay.
3. **(Khó)** Nhờ AI viết một script xử lý dữ liệu cỡ 100 dòng. Liệt kê mọi quyết định phân tích ẩn trong script mà mình không yêu cầu. Quyết định nào có thể đổi kết luận?

[Lời giải phần D](../loi-giai/d.md)
