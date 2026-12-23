# C4. Quan hệ nhân quả

**Câu hỏi của bài.** Khi nào được viết chữ "vì"?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Nghiên cứu sinh dùng AI nhiều hơn có nhiều bài báo hơn. Viết ba cách giải thích, trong đó chỉ một cách nói AI giúp viết bài.
    2. Trong số bài được nhận ở một hội nghị, bài càng mới lạ thì trung bình càng kém chặt chẽ. Có phải tính mới làm hại độ chặt chẽ không?

## Hai câu hỏi khác nhau

- **Dự đoán:** thấy $X$ thì đoán $Y$ thế nào? Tương quan là đủ.
- **Nhân quả:** **làm cho** $X$ thay đổi thì $Y$ thay đổi thế nào? Tương quan không đủ.

Nhiều bài báo muốn trả lời câu thứ hai nhưng ngại, nên viết "có liên quan đến" rồi khuyến nghị hành động như thể đã chứng minh nhân quả. [Hernán (2018)](https://doi.org/10.2105/AJPH.2018.304337) khuyên nói thẳng rằng mục tiêu là nhân quả, vì chỉ khi đó người viết mới phải bảo vệ các giả định cần thiết.

## Ba cấu trúc tạo ra tương quan

| Cấu trúc | Sơ đồ | Có nên điều chỉnh theo $Z$ không? |
|---|---|---|
| Gây nhiễu | $X \leftarrow Z \rightarrow Y$ | **Có**, nếu không sẽ thấy tương quan giả |
| Trung gian | $X \rightarrow Z \rightarrow Y$ | **Không**, nếu muốn tác dụng toàn phần. Điều chỉnh sẽ xóa mất nó |
| Va chạm | $X \rightarrow Z \leftarrow Y$ | **Không**. Điều chỉnh hoặc chọn mẫu theo $Z$ **tạo ra** tương quan giả |

Bảng này cho thấy lời khuyên "cứ đưa hết các biến vào hồi quy cho chắc" là sai. Muốn biết biến nào cần điều chỉnh phải có sơ đồ nhân quả, và sơ đồ đến từ hiểu biết về lĩnh vực, không đến từ bảng dữ liệu.

## Biến gây nhiễu

Mô phỏng: năng lực sẵn có đẩy cả mức dùng công cụ lẫn kết quả. Công cụ **không có tác dụng gì**.

```python
import numpy as np
from scithink.causal import confounded

print(confounded(200_000, np.random.default_rng(0), effect=0.0))
```

Bỏ qua năng lực, hệ số hồi quy là 0,50. Điều chỉnh theo năng lực, hệ số về 0,00. Nếu tác dụng thật là **có hại** ($-0{,}2$), phân tích ngây thơ cho $+0{,}30$: sai cả dấu.

## Biến va chạm

Câu dự đoán số 2. Giả sử tính mới $X$ và độ chặt chẽ $Y$ hoàn toàn độc lập ở mọi bản thảo. Hội nghị nhận bản có tổng điểm $X+Y$ thuộc nhóm cao nhất.

!!! theorem "Mệnh đề C4.1 (chọn theo tổng tạo ra tương quan âm)"
    Cho $X, Y$ độc lập, cùng phân phối chuẩn tắc. Chỉ giữ các cặp có $X+Y$ vượt một ngưỡng. Trong nhóm được giữ, tương quan giữa $X$ và $Y$ bằng $\dfrac{v-1}{v+1}$, với $v<1$ là tỉ số giữa phương sai của $X+Y$ sau khi chọn và trước khi chọn. Tương quan này luôn âm.

??? proof "Chứng minh"
    Đặt $S=X+Y$, $D=X-Y$. Với $X,Y$ chuẩn độc lập cùng phương sai, $S$ và $D$ độc lập, đều có phương sai 2. Chọn theo $S$ không ảnh hưởng đến $D$. Sau khi chọn, $\operatorname{Var}(S)=2v$, $\operatorname{Var}(D)=2$, và hai biến vẫn độc lập.

    Vì $X=(S+D)/2$, $Y=(S-D)/2$: $\operatorname{Cov}(X,Y) = \frac14(2v-2)$ và $\operatorname{Var}(X)=\operatorname{Var}(Y)=\frac14(2v+2)$. Tỉ số là $(v-1)/(v+1)$.

    Phân phối chuẩn bị cắt một phía có phương sai nhỏ hơn phương sai gốc, nên $v<1$ và tương quan âm.

![Tính mới và độ chặt chẽ của 3000 bản thảo mô phỏng; nhóm được nhận nằm ở góc trên bên phải và có tương quan âm](../assets/c4-va-cham.svg)

Với tỉ lệ nhận 10%, tương quan trong nhóm được nhận khoảng $-0{,}71$, dù ở toàn bộ bản thảo là 0. Người chỉ đọc bài đã công bố sẽ "phát hiện" một sự đánh đổi không tồn tại. Hiện tượng chọn mẫu này có thể làm lệch đáng kể các tương quan quan sát được trong nghiên cứu thật ([Munafò và cộng sự, 2018](https://doi.org/10.1093/ije/dyx206)).

## Can thiệp ngẫu nhiên và các phương án thay thế

Ngẫu nhiên hóa cắt mọi mũi tên đi **vào** $X$, nên không cần biết hết các biến gây nhiễu. Trong học máy, người làm thường tự do can thiệp, nên hãy tận dụng: đổi đúng một thứ, giữ nguyên phần còn lại, lặp lại nhiều seed.

Khi không can thiệp được, một cách nghĩ có kỷ luật là viết ra **thử nghiệm mục tiêu**: nếu được làm thử nghiệm ngẫu nhiên lý tưởng thì ai tham gia, nhận gì, theo dõi từ lúc nào? Sau đó thiết kế phân tích quan sát sao cho mô phỏng thử nghiệm đó gần nhất ([Hernán và Robins, 2016](https://doi.org/10.1093/aje/kwv254)).

Ngẫu nhiên hóa không sửa được một mẫu đã lệch từ trước khi chia nhóm. Trong thí nghiệm mới hơn của nhóm METR, nhắc ở bài [A1](../a-nen-tang/01-hoc-lai-tu-duy.md), lập trình viên không nộp những việc mà họ không muốn làm thiếu AI. So sánh giữa hai nhóm vẫn công bằng với những việc được nộp, nhưng kết quả không còn đại diện cho mọi việc của họ.

## Khi có AI tham gia

- AI viết code hồi quy rất nhanh và thường thêm "biến kiểm soát" theo thói quen. Trước khi chạy, yêu cầu một sơ đồ nhân quả bằng chữ, rồi **tự vẽ lại** và phản biện từng mũi tên.
- Nhờ AI liệt kê biến gây nhiễu có thể có là việc hợp lý, vì ở đây bỏ sót đắt hơn thừa.
- Với mỗi biến được đề xuất, hỏi: nó xảy ra **trước hay sau** $X$? Biến xảy ra sau thường là trung gian hoặc va chạm.

## Hiểu sai thường gặp

- **"Mẫu lớn thì hết nhiễu."** Mẫu lớn cho ước lượng rất chính xác của một con số sai.
- **"Đã điều chỉnh nhiều biến nên là nhân quả."** Chỉ đúng nếu tập biến đó chặn hết đường nhiễu và không mở đường va chạm.
- **"Tương quan không phải nhân quả nên tương quan vô dụng."** Tương quan là manh mối. Nó đòi hỏi một câu hỏi tiếp theo.

## Việc mang về

Tìm trong bản thảo của mình một câu có chữ "vì", "nhờ" hoặc "giúp". Vẽ sơ đồ ba nút. Chỉ ra thí nghiệm nào trong bài đã cắt đường nhiễu. Nếu không có, sửa câu hoặc thêm thí nghiệm.

## Bài tập

1. **(Dễ)** Phân loại $Z$ là gây nhiễu, trung gian hay va chạm: $X$ là dùng AI, $Y$ là điểm thi, $Z$ là (a) số giờ tự luyện giảm do dùng AI, (b) năm học, (c) được chọn vào lớp nâng cao dựa trên cả $X$ và $Y$.
2. **(Trung bình)** Làm [hồ sơ 3](../thuc-hanh/index.md).
3. **(Khó)** Dùng `collider` với tỉ lệ nhận 50%, 10% và 1%. Tương quan thay đổi thế nào? Dùng Mệnh đề C4.1 để giải thích chiều hướng đó.

[Lời giải phần C](../loi-giai/c.md)
