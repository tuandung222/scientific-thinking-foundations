# D2. Đánh giá mô hình và rò rỉ dữ liệu

**Câu hỏi của bài.** Phương pháp mới cao hơn baseline 2 điểm. Còn những cách giải thích nào khác ngoài "phương pháp tốt hơn"?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Phương pháp mới và baseline thật ra **giống hệt nhau**. Phương pháp mới được thử 20 cấu hình, baseline chạy 1 lần. Xác suất phương pháp mới "thắng" là bao nhiêu?
    2. Dữ liệu 50 mẫu, 5000 đặc trưng, nhãn ngẫu nhiên. Chọn 20 đặc trưng tốt nhất rồi kiểm định chéo. Độ chính xác thu được khoảng bao nhiêu?

## Ngân sách tinh chỉnh không cân bằng

!!! theorem "Mệnh đề D2.1 (nhiều lượt thử thì dễ thắng)"
    Hai phương pháp có cùng phân phối kết quả (liên tục). Một bên báo cáo kết quả tốt nhất trong $k$ lần chạy độc lập, bên kia tốt nhất trong $m$ lần. Xác suất bên thứ nhất cao hơn là $\dfrac{k}{k+m}$.

??? proof "Chứng minh"
    Cả $k+m$ kết quả độc lập, cùng phân phối, và gần như chắc chắn không trùng nhau. Vì đối xứng, mỗi kết quả có xác suất $1/(k+m)$ là lớn nhất. Bên thứ nhất thắng khi kết quả lớn nhất thuộc về $k$ lần chạy của họ, xác suất $k/(k+m)$.

Hai mươi lần thử so với một lần: thắng với xác suất 95%, dù không có gì khác nhau. Con số này không phụ thuộc vào độ lớn của nhiễu. Độ lớn khoảng cách thì có: lần tốt nhất trong 20 lần cao hơn trung bình khoảng 1,9 độ lệch chuẩn, trong 5 lần khoảng 1,2.

Vì vậy bài báo cần cho biết **ngân sách tinh chỉnh** của mỗi bên. Một nghiên cứu cho thấy nhiều phép so sánh trong xử lý ngôn ngữ sẽ đổi kết luận nếu đổi ngân sách tính toán ([Dodge và cộng sự, 2019](https://arxiv.org/abs/1909.03004)). Trong học tăng cường sâu, khác biệt do seed và do môi trường có thể lớn đến mức khó diễn giải kết quả ([Henderson và cộng sự, 2018](https://arxiv.org/abs/1709.06560)).

## Rò rỉ dữ liệu

**Rò rỉ** là khi thông tin lẽ ra không có lúc dự đoán lại lọt vào quá trình huấn luyện hoặc chọn mô hình.

![Trên dữ liệu nhiễu, quy trình đúng cho kết quả quanh 50%, quy trình rò rỉ cho kết quả quanh 96%](../assets/d2-ro-ri.svg)

Hình trên là câu trả lời cho dự đoán số 2. Nhãn hoàn toàn ngẫu nhiên, nhưng chọn đặc trưng trên **toàn bộ** dữ liệu trước khi chia fold cho độ chính xác khoảng 96%. Chọn đặc trưng **trong từng fold** đưa kết quả về quanh mức 50%.

Khảo sát của [Kapoor và Narayanan (2023)](https://doi.org/10.1016/j.patter.2023.100804) tìm thấy lỗi rò rỉ ở 17 lĩnh vực, ảnh hưởng đến 294 bài báo. Con số này theo bản đăng tạp chí. Bản arXiv năm 2022 ghi 329, còn [danh sách cập nhật tháng 5/2024](https://reproducible.cs.princeton.edu/) đã lên 648 bài ở 30 lĩnh vực. Khi trích dẫn một con số, cần nói rõ phiên bản. Trong nghiên cứu tái lập của họ về dự báo nội chiến, ưu thế của mô hình học máy phức tạp biến mất khi sửa rò rỉ.

Những dạng hay gặp:

| Dạng | Ví dụ | Cách phát hiện |
|---|---|---|
| Tiền xử lý trên toàn bộ | Chuẩn hóa, chọn đặc trưng, điền thiếu trước khi chia | Mọi bước có `fit` phải nằm trong fold |
| Trùng mẫu | Cùng bệnh nhân, cùng tài liệu ở cả hai tập | Chia theo nhóm, tìm bản gần trùng |
| Rò rỉ thời gian | Dùng tương lai đoán quá khứ | Chia theo thời gian |
| Đặc trưng là hệ quả của nhãn | Dùng "có kê thuốc X" để đoán bệnh cần thuốc X | Hỏi: lúc dự đoán đã có cột này chưa? |
| Chọn mô hình trên tập test | Chạy 50 cấu hình, báo cáo điểm test cao nhất | Khóa tập test, mở một lần |
| Nhiễm dữ liệu huấn luyện | Bộ benchmark đã nằm trong dữ liệu huấn luyện của mô hình ngôn ngữ | Bộ câu hỏi tạo mới, biến thể đổi số |

Hàng cuối là vấn đề riêng của thời mô hình ngôn ngữ. Khi chỉ đổi các con số trong đề toán, điểm của mọi mô hình trong nghiên cứu GSM-Symbolic đều giảm ([Mirzadeh và cộng sự, 2024](https://arxiv.org/abs/2410.05229)).

## Yêu cầu tối thiểu của một so sánh đáng tin

1. Cùng dữ liệu, cùng cách chia, cùng ngân sách tinh chỉnh. Ghi rõ ngân sách.
2. Ít nhất 5 seed cho mỗi bên. Báo cáo từng giá trị, không chỉ trung bình.
3. So sánh theo cặp khi có thể: cùng seed, cùng mẫu test.
4. Báo cáo khoảng tin cậy của **chênh lệch**, không phải hai khoảng riêng.
5. Một baseline đơn giản được làm kỹ. Baseline yếu là cách dễ nhất để có kết quả đẹp mà không nhận ra.
6. Một phép thử **xáo trộn nhãn**. Nếu điểm vẫn cao thì đang rò rỉ.

[Bouthillier và cộng sự (2021)](https://arxiv.org/abs/2103.03098) phân tích các nguồn dao động này và cho thấy việc thay đổi nhiều nguồn cùng lúc giữa các lần chạy cho ước lượng tốt hơn với cùng chi phí.

## Dùng mô hình ngôn ngữ làm giám khảo

Mô hình ngôn ngữ chấm điểm nhanh và rẻ, nhưng có thiên lệch đã được đo: ưu tiên vị trí, ưu tiên câu dài, ưu tiên đầu ra của chính nó ([Zheng và cộng sự, 2023](https://arxiv.org/abs/2306.05685); [Panickssery và cộng sự, 2024](https://arxiv.org/abs/2404.13076)). Trước khi dùng:

- Chấm tay ít nhất 100 mẫu, đo độ đồng thuận với giám khảo máy, báo cáo con số đó.
- Đổi thứ tự hai câu trả lời và chấm lại. Tỉ lệ đổi ý là một thước đo độ tin.
- Không dùng cùng một mô hình vừa tạo vừa chấm.

## Khi có AI tham gia

Code đánh giá do AI viết hay đúng cú pháp và sai quy trình. Yêu cầu hai thứ đi kèm: test xáo trộn nhãn, và test với một mô hình tầm thường có điểm biết trước (luôn đoán lớp đông nhất). Nếu AI được giao tối ưu một con số, hãy kiểm tra **cách** nó đạt con số đó: có nghiên cứu ghi nhận mô hình suy luận tìm cách lách luật khi được yêu cầu thắng một chương trình cờ vua ([Bondarenko và cộng sự, 2025](https://arxiv.org/abs/2502.13295)).

## Hiểu sai thường gặp

- **"Có tập validation nên không rò rỉ."** Tập validation đã dùng 200 lần thì cũng đã bị học.
- **"Chênh 2 điểm trên 1000 mẫu là rõ."** Sai số chuẩn của một tỉ lệ 80% trên 1000 mẫu đã là 1,3 điểm.
- **"Baseline kém là do bản thân baseline."** Có thể do người chạy baseline.

## Việc mang về

Chạy phép thử xáo trộn nhãn trên quy trình đánh giá hiện tại. Nếu chưa từng chạy, dự đoán trước con số và ghi vào sổ.

## Bài tập

1. **(Dễ)** Phương pháp mới thử 9 cấu hình, baseline thử 3. Hai bên như nhau. Xác suất phương pháp mới thắng?
2. **(Trung bình)** Làm [hồ sơ 1 và hồ sơ 2](../thuc-hanh/index.md).
3. **(Khó)** Quy trình: chia train và test, tìm siêu tham số bằng 5-fold trên train, huấn luyện lại, đo trên test. Kết quả không vừa ý nên sửa mô hình rồi lặp lại 15 lần. Lỗi nằm ở đâu, mức độ lạc quan phụ thuộc vào điều gì? Mô phỏng để kiểm tra.

[Lời giải phần D](../loi-giai/d.md)
