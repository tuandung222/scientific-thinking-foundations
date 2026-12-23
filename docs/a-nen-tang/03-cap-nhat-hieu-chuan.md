# A3. Xác suất, cập nhật và hiệu chuẩn

**Câu hỏi của bài.** Làm sao biết mức tự tin của mình có đáng tin không?

!!! predict "Làm trước khi đọc (15 phút, không dùng AI)"
    Với mỗi câu, viết xác suất từ 0 đến 100% rằng câu đó đúng. Kiểm tra sau bằng một nguồn đáng tin.

    1. Khoảng cách trung bình từ Trái Đất đến Mặt Trăng lớn hơn 30 lần đường kính Trái Đất.
    2. Bài báo "Attention Is All You Need" được đưa lên arXiv vào năm 2016.
    3. Thí nghiệm tiếp theo của mình sẽ cho kết quả đúng như mong đợi.
    4. Đoạn code dài gần nhất do AI viết cho mình còn ít nhất một lỗi.

## Niềm tin có mức độ

Nói "tin" hoặc "không tin" bỏ mất phần thông tin quan trọng nhất. Viết niềm tin thành xác suất đem lại hai lợi ích: thấy được mình thay đổi bao nhiêu khi có bằng chứng, và về sau chấm điểm được.

Công thức cập nhật là Mệnh đề [A2.1](02-tuyen-bo-bang-chung.md): lấy tỉ lệ cược ban đầu nhân với tỉ số khả dĩ. Vài hệ quả đáng nhớ:

- Bằng chứng yếu nhưng độc lập **cộng dồn được**. Ba bằng chứng có tỉ số 3 nhân lại thành 27.
- Bằng chứng **không độc lập** không được nhân. Ba bài blog cùng chép một nguồn vẫn là một bằng chứng.
- Tiên nghiệm có trọng lượng. Xem mục tiếp theo.

## Tỉ lệ nền và độ tin của một phát hiện

Giả sử trong một lĩnh vực, chỉ 10% giả thuyết đem ra thử là đúng. Mọi người làm hoàn toàn trung thực, lực thống kê 80%, ngưỡng 5%. Trong những kết quả có $p<0{,}05$, bao nhiêu phần là đúng?

| Tỉ lệ giả thuyết đúng | Lực | Phần đúng trong các kết quả "có ý nghĩa" |
|---|---|---|
| 50% | 80% | 94% |
| 10% | 80% | 64% |
| 10% | 20% | 31% |
| 1% | 80% | 14% |

*Tính bằng `positive_predictive_value`, với ngưỡng 5%.*

Đây là lõi lập luận trong bài nổi tiếng của [Ioannidis (2005)](https://doi.org/10.1371/journal.pmed.0020124): một kết quả có ý nghĩa thống kê đáng tin đến đâu phụ thuộc vào tỉ lệ nền, lực và ngưỡng, chưa kể thiên lệch.

Hàng cuối nói một điều mới trong thời AI. Khi máy sinh ra hàng nghìn giả thuyết với chi phí gần bằng không, tỉ lệ giả thuyết đúng trong đống đó có thể tụt xuống rất thấp. Nếu bộ lọc vẫn là ngưỡng 5% thì phần lớn thứ lọt qua là sai. **Sinh ý tưởng rẻ đi thì tiêu chuẩn kiểm định phải chặt lên.**

## Hiệu chuẩn

Một người được **hiệu chuẩn tốt** nếu trong những lần nói 70%, sự việc xảy ra khoảng 70%. Điểm Brier chấm một dãy dự đoán xác suất $p_i$ với kết quả $o_i\in\{0,1\}$:

$$\text{Brier} = \frac1n\sum_i (p_i-o_i)^2.$$

Thấp là tốt. Luôn nói 50% thì được đúng 0,25.

!!! theorem "Mệnh đề A3.1 (Brier thưởng cho sự thành thật)"
    Giả sử người dự đoán tin rằng sự việc xảy ra với xác suất $q$. Điểm Brier kỳ vọng theo niềm tin đó đạt cực tiểu duy nhất khi nêu $p=q$. Nêu $p \neq q$ làm điểm kỳ vọng tệ hơn đúng $(p-q)^2$.

??? proof "Chứng minh"
    Kỳ vọng là $q(p-1)^2 + (1-q)p^2 = p^2 - 2pq + q = (p-q)^2 + q(1-q)$. Số hạng thứ hai không phụ thuộc $p$. Số hạng thứ nhất bằng 0 khi và chỉ khi $p=q$.

Hệ quả: với niềm tin đang có, nói quá hay nói bớt đều làm điểm kỳ vọng tệ đi. Muốn điểm tốt lên thì phải biết nhiều hơn, hoặc chỉnh niềm tin cho khớp với tần suất thật.

Hiệu chuẩn rèn được. Trong một giải dự báo địa chính trị kéo dài hai năm, ba can thiệp cải thiện cả hiệu chuẩn lẫn độ phân giải: huấn luyện về xác suất, làm việc theo nhóm, và gom những người dự báo giỏi nhất vào nhóm riêng ([Mellers và cộng sự, 2014](https://doi.org/10.1177/0956797614524255)).

## Sổ dự đoán

Tạo một tệp `so-du-doan.csv`:

```text
ngay,du_doan,xac_suat,ket_qua
2027-01-04,Ablation bỏ lớp chuẩn hóa làm loss tăng hơn 5%,0.8,1
2027-01-05,Đoạn code AI viết qua hết test tự viết ngay lần đầu,0.6,0
2027-01-08,Reviewer sẽ hỏi về baseline còn thiếu,0.7,
```

Chấm điểm bằng:

```bash
uv run python -m scithink.calibration so-du-doan.csv
```

Quy tắc duy nhất: **ghi trước khi biết kết quả**. Nên có một nhóm dự đoán riêng cho đầu ra của AI. Sau vài tuần, sổ sẽ cho biết mình đang tin AI quá mức ở loại việc nào.

## Khi có AI tham gia

- Hỏi AI "bạn chắc bao nhiêu phần trăm" thì nhận về một con số. Con số đó chỉ có nghĩa nếu đã từng được chấm trên các câu hỏi tương tự. Hãy chấm nó như chấm chính mình.
- Mô hình ngôn ngữ có xu hướng đoán thay vì nói không biết. Một phân tích cho rằng nguyên nhân nằm ở cách huấn luyện và chấm điểm: đoán được thưởng nhiều hơn thừa nhận không chắc ([Kalai và cộng sự, 2025](https://arxiv.org/abs/2509.04664)).
- Giọng văn chắc chắn không phải là xác suất. Khi đọc đầu ra của AI, tự gán xác suất cho từng khẳng định quan trọng trước khi kiểm tra.

## Hiểu sai thường gặp

- **"Hiệu chuẩn tốt là đủ."** Luôn nêu tần suất chung thì hiệu chuẩn hoàn hảo mà vô dụng. Cần thêm **độ phân giải**: phân biệt được việc sẽ xảy ra với việc không.
- **"Xác suất chủ quan thì tùy tiện."** Nó chủ quan ở điểm xuất phát, nhưng phải tuân theo luật cập nhật và bị chấm bằng thực tế.
- **"Vài chục dự đoán là biết mình giỏi chưa."** Với 50 dự đoán chia năm khoảng, mỗi khoảng chỉ có chừng mười điểm, dao động còn lớn.

## Việc mang về

Mở sổ dự đoán hôm nay. Ghi năm dự đoán về công việc tuần tới, trong đó ít nhất hai dự đoán về chất lượng đầu ra của AI.

## Bài tập

1. **(Dễ)** Tính điểm Brier của dãy dự đoán (0,9; 0,6; 0,2) với kết quả (1; 0; 0).
2. **(Trung bình)** Dùng AI sinh 1000 giả thuyết, giả sử 2% là đúng. Lực 80%, ngưỡng 5%. Có bao nhiêu kết quả "có ý nghĩa", bao nhiêu trong đó là sai? Ngưỡng nào đưa phần đúng lên ít nhất 80%, nếu lực giữ nguyên?
3. **(Khó)** Hai người cùng có Brier 0,20 trên cùng một bộ câu hỏi. Dùng `decomposition` để dựng một ví dụ trong đó một người hiệu chuẩn tốt nhưng phân giải kém, người kia ngược lại. Ai dễ cải thiện hơn, vì sao?

[Lời giải phần A](../loi-giai/a.md)
