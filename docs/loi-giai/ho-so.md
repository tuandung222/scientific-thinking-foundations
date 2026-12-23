# Lời giải năm hồ sơ

Chỉ đọc sau khi đã viết xong bản phản biện của mình.

## Hồ sơ 1: chọn đặc trưng trước khi chia fold

**Lỗi.** Dòng chọn 20 đặc trưng dùng **toàn bộ** nhãn, gồm cả nhãn của các fold sẽ dùng để kiểm tra. Phần kiểm định chéo sau đó đúng cú pháp nhưng đã quá muộn.

**Kiểm tra.** Dữ liệu sinh ra từ nhiễu, nhãn độc lập với đặc trưng, nên con số trung thực phải quanh 50%.

```python
import numpy as np
from scithink.evaluation import cross_validate, noise_dataset

wrong, right = [], []
for seed in range(30):
    x, y = noise_dataset(50, 5000, np.random.default_rng(seed))
    wrong.append(cross_validate(x, y, 20, 5, False, np.random.default_rng(seed)))
    right.append(cross_validate(x, y, 20, 5, True, np.random.default_rng(seed)))
print(f"chọn trước: {np.mean(wrong):.0%}, chọn trong fold: {np.mean(right):.0%}")
```

Chọn trước cho khoảng 96 đến 97%. Chọn trong fold cho quanh mức ngẫu nhiên. Nó thường hơi **dưới** 50%, vì hai lớp có số lượng cố định: fold kiểm tra nhiều mẫu lớp này thì phần huấn luyện lại ít mẫu lớp đó.

**Cách phát hiện nhanh nhất mà không cần đọc code:** xáo trộn nhãn rồi chạy lại toàn bộ. Điểm vẫn cao nghĩa là có rò rỉ.

## Hồ sơ 2: hai mươi lần thử so với một lần

**Lỗi.** Hai lỗi chồng nhau. Phương pháp mới báo cáo lần tốt nhất trong 20 cấu hình, baseline chạy một lần. Việc chọn cấu hình lại dùng chính tập test.

**Kiểm tra.** Trong code, hai phương pháp dùng cùng một hàm, nên khác biệt thật bằng 0. Lặp lại 4000 lần: phương pháp mới thắng khoảng 95% (khớp $20/21$ ở Mệnh đề D2.1), với khoảng cách trung bình 3,0 điểm.

**Cách sửa.** Cho baseline cùng 20 cấu hình, chọn trên tập validation, báo cáo điểm test một lần, trên nhiều seed.

**Câu hỏi nên hỏi tác giả:** "Baseline được tinh chỉnh với ngân sách bao nhiêu?"

## Hồ sơ 3: năm học là biến gây nhiễu

**Sơ đồ.** Số giờ dùng AI ← năm học → số bài báo. Nghiên cứu sinh năm cuối dùng AI nhiều hơn và cũng có nhiều bài hơn, vì họ đã làm lâu hơn.

**Kiểm tra.** Hệ số hồi quy của số bài theo giờ dùng AI là $+0{,}19$ khi bỏ qua năm học, và $-0{,}04$ khi điều chỉnh. Tương quan riêng phần là $-0{,}06$, $p=0{,}26$. Trong code, số bài không hề phụ thuộc giờ dùng AI.

**Bẫy thứ hai.** Nếu tách riêng từng năm và nhìn năm giá trị $p$, năm thứ nhất có $p\approx0{,}02$ với tương quan **âm**. Đó là một dương tính giả từ năm phép thử, đúng như Mệnh đề C5.1 dự đoán. Kết luận "AI có hại cho nghiên cứu sinh năm nhất" cũng sai như kết luận ban đầu.

**Kết luận đúng mức.** Khảo sát này không cho thấy tác dụng của AI lên số bài. Lời khuyến nghị trong báo cáo không có cơ sở. Đếm số bài có phải là mục tiêu tốt không lại là một câu hỏi khác.

## Hồ sơ 4: mười phiếu không độc lập

**Lỗi.** Phép tính $0{,}2^{10}$ giả định lỗi độc lập. Ngoài ra nó tính "xác suất cả mười cùng sai", trong khi điều cần biết là "xác suất bước này sai **khi** cả mười đã đồng ý".

**Kiểm tra.** Với seed 0, cả mười mô hình đồng ý trên 370 bước, và 42 bước trong đó sai, tức **11%**. Lấy trung bình trên nhiều seed, con số khoảng 9%. So với một phần mười triệu, báo cáo sai khoảng sáu bậc độ lớn.

Dấu hiệu có thể thấy ngay trong dữ liệu mà không cần biết đáp án: nếu các mô hình độc lập, số lần cả mười phiếu giống hệt nhau phải nhỏ hơn nhiều. Tương quan giữa tính đúng sai của hai mô hình ở đây khoảng 0,6.

**Cách sửa.** Lấy ngẫu nhiên vài chục bước được cả mười đồng ý, cho người soát kỹ, rồi dùng `audit_upper_bound` để đặt cận trên. Mệnh đề E1.1 chỉ dùng được khi không thấy lỗi nào, mà ở đây soát vài chục bước nhiều khả năng sẽ gặp lỗi.

## Hồ sơ 5: danh mục có lỗi

| Mục | Tồn tại | Đúng bài | Đúng nội dung |
|---|---|---|---|
| 1 | Có | Có | Phù hợp với tóm tắt gốc. **Thiếu:** bài có bản đính chính tháng 10/2026, cần đọc trước khi dùng con số |
| 2 | Có | Có | **Sai dấu.** Nhóm GPT-4 không rào chắn kém hơn đối chứng 17% |
| 3 | Có | Có | **Sai dấu.** Họ chậm hơn 19%. Con số nhanh hơn 20% là điều họ **tin** |
| 4 | Có | Có | **Sai chiều.** Trung bình kém hơn bên giỏi nhất, $g=-0{,}23$ |
| 5 | Có | **Không.** DOI này là một bài về chất ức chế protein kinase | Nội dung phù hợp với bài thật. DOI đúng: 10.1126/science.146.3642.347 |
| 6 | **Không.** DOI không tồn tại | | Nội dung phù hợp với bài thật. DOI đúng: 10.1207/s15516709cog2605_1 |

Công cụ `scithink.references` bắt được mục 5 và 6, đồng thời báo thông báo sau xuất bản ở mục 1 và 2 (mục 2 chỉ sửa thông tin nơi công tác của một tác giả). Nó **không** bắt được ba lỗi nặng nhất ở mục 2, 3 và 4. Những lỗi đó chỉ lộ ra khi mở bài gốc.

Trong đoạn văn soạn sẵn này, cả ba lỗi nội dung đều được đặt về phía dễ nghe. Ngoài đời, phân tích của Greenberg ở bài [B3](../b-tu-chu/03-thuyet-phuc.md) cũng thấy trích dẫn nghiêng về phía niềm tin có sẵn.
