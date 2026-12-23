# E3. Quy trình cá nhân chống lệ thuộc

**Câu hỏi của bài.** Làm sao dùng AI hằng ngày mà năng lực của mình vẫn tăng, và làm sao biết điều đó bằng số đo?

!!! predict "Làm trước khi đọc (5 phút, không dùng AI)"
    1. Nếu tháng tới không có AI, loại việc nào của mình sẽ chậm đi nhiều nhất? Bao nhiêu phần trăm?
    2. Làm thế nào để kiểm tra dự đoán ở câu 1 mà không cần bỏ AI cả tháng?

## Vòng làm việc bốn bước

Mỗi việc đáng học đi qua bốn bước. Thứ tự quan trọng hơn thời lượng.

1. **Nghĩ trước.** Viết câu trả lời của mình, dù thô, kèm mức tự tin. Tối thiểu 10 phút hoặc đến khi bí thật sự.
2. **Hỏi sau.** Đưa AI bài toán mà không đưa câu trả lời của mình (tránh nịnh theo). Hoặc đưa bản làm và hỏi "có lỗi hay không, nếu có thì ở dòng nào", không yêu cầu sửa.
3. **Kiểm tra.** Dùng mức 1 đến 4 ở bài [E2](02-kiem-chung-dau-ra.md). Ghi ai đúng: mình, AI, cả hai, hay không ai.
4. **Viết lại từ trí nhớ.** Đóng cửa sổ AI, viết lại lời giải bằng lời mình. Vấp ở đâu là chưa học được ở đó.

Cơ sở của vòng này: bước 1 dựa trên kết quả về việc buộc suy nghĩ trước khi nhận lời khuyên ([Buçinca và cộng sự, 2021](https://arxiv.org/abs/2102.09692)), bước 4 dựa trên hiệu quả của việc tự nhớ lại so với đọc lại ([Roediger và Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)). **Cả vòng bốn bước gộp lại thì chưa được thử nghiệm.** Phần cuối bài hướng dẫn tự thử trên chính mình.

Với việc thuộc ô "giao hẳn" ở bài [E1](01-phan-cong.md), bỏ qua vòng này. Áp dụng cho mọi việc thì sẽ bỏ cuộc sau một tuần.

## Lịch giữ kỹ năng

| Tần suất | Việc | Thời lượng |
|---|---|---|
| Mỗi ngày | Khối làm việc đầu tiên không mở AI | 60 đến 90 phút |
| Mỗi tuần | Một bài báo đọc lượt 2 đầy đủ, tự viết bảng tuyên bố | 1 đến 2 giờ |
| Mỗi tuần | Một thứ dựng lại từ trí nhớ: chứng minh, thuật toán, sơ đồ | 45 phút |
| Mỗi tháng | Một việc trọn vẹn không AI ở kỹ năng tầng 2 | Nửa ngày |
| Mỗi tháng | Chấm sổ dự đoán, xem lại nhật ký AI | 30 phút |

Lịch này là đề xuất hợp lý, không phải liều lượng đã được chứng minh. Chỉnh theo số đo của mình.

## Dấu hiệu cảnh báo

Trả lời có hoặc không, mỗi tháng một lần:

- Mở AI trước khi đọc hết đề bài.
- Không nói lại được vì sao đã chọn cách làm hiện tại.
- Tháng này chưa bắt được lỗi nào của AI. Có thể AI rất tốt, hoặc việc kiểm tra đã ngừng hoạt động. Cài một lỗi để biết.
- Ngại trình bày khi không có máy.
- Mọi ý tưởng mới trong tháng đều bắt đầu từ một câu trả lời của AI.

Hai câu "có" trở lên thì thu hẹp phạm vi giao việc trong tháng tới.

## Tự thử nghiệm trên một người

Cảm giác về năng suất có thể sai cả dấu, như đã thấy ở bài [A1](../a-nen-tang/01-hoc-lai-tu-duy.md). Một thử nghiệm ngẫu nhiên nhỏ trên chính mình cho câu trả lời tốt hơn.

1. **Chọn câu hỏi hẹp.** Ví dụ: "Với bài toán gỡ lỗi cỡ 30 phút, dùng AI có làm mình nhanh hơn không?" và "một tuần sau mình còn nhớ cách sửa không?"
2. **Ghép cặp.** Tìm các cặp việc tương đương. Ghép **trước**.
3. **Tung xu** trong mỗi cặp để chọn việc nào được dùng AI.
4. **Đo hai thứ:** thời gian hoàn thành, và điểm tự làm lại sau một tuần khi không có AI. Chỉ đo thứ nhất thì bỏ lỡ đúng phần quan trọng.
5. **Viết trước** cách phân tích và ngưỡng quyết định.

```bash
uv run python -m scithink.selftrial 12 2026
```

Lệnh trên in lịch cho 12 cặp với seed 2026. Phân tích bằng kiểm định hoán vị: nếu AI không có tác dụng gì, dấu của mỗi hiệu trong cặp là kết quả tung xu.

!!! theorem "Mệnh đề E3.1 (số cặp tối thiểu)"
    Với $n$ cặp, việc chia ngẫu nhiên cho $2^n$ cách gán ngang nhau. Khi không có tác dụng, $p$-value của kiểm định hoán vị hai phía là hợp lệ mà không cần giả định phân phối, và giá trị nhỏ nhất có thể đạt là $2/2^n$. Vì vậy với 5 cặp trở xuống, không kết quả nào đạt được $p<0{,}05$.

??? proof "Chứng minh"
    Dưới giả thuyết không có tác dụng, đổi nhãn trong một cặp chỉ đổi dấu của hiệu, và mỗi mẫu dấu có xác suất $2^{-n}$. $p$-value là tỉ lệ mẫu dấu có trị tuyệt đối trung bình không nhỏ hơn giá trị quan sát, nên $P(p\le a)\le a$ với mọi $a$.

    Tập mẫu dấu này luôn chứa mẫu quan sát và mẫu đảo toàn bộ dấu của nó, nên $p\ge 2/2^n$. Dấu bằng xảy ra khi mọi hiệu khác 0 và cùng dấu. Với $n=5$: $2/32 = 0{,}0625 > 0{,}05$. Với $n=6$: $2/64\approx 0{,}031$.

```python
from scithink.selftrial import paired_permutation

# Ví dụ giả định, số liệu chỉ để minh họa: phút tiết kiệm được khi dùng AI, 12 cặp
minutes = [6, -2, 9, 4, -5, 8, 3, 7, -1, 5, 2, 10]
print(round(paired_permutation(minutes), 3))  # 0.022
```

Kỳ vọng thực tế: với 12 cặp, một tác dụng bằng 0,8 độ lệch chuẩn của hiệu trong cặp được phát hiện khoảng 71% số lần. Với 8 cặp thì khoảng 48%. Thử nghiệm nhỏ chỉ bắt được tác dụng lớn, và đúng là tác dụng lớn mới đáng để đổi thói quen.

Giới hạn cần ghi rõ: không thể làm mù, kết quả chỉ áp dụng cho **mình**, cho **loại việc đó**, với **công cụ hiện tại**.

## Nhật ký AI

Mỗi ngày tối đa ba dòng, chỉ cho việc quan trọng:

```text
Việc | Mình nghĩ trước (tin %) | AI nói | Kiểm tra bằng | Ai đúng
```

Sau một tháng, bảng này cho hai con số có ích: tỉ lệ AI đúng khi mình sai, và tỉ lệ mình đúng khi AI sai. Con số thứ hai là giá trị mình đang đóng góp. Nếu nó về gần 0 ở một loại việc, có hai cách đọc: việc đó nên giao hẳn, hoặc kỹ năng cần rèn lại. Bảng bốn ô ở bài E1 giúp chọn.

## Hiểu sai thường gặp

- **"Phải kỷ luật thép."** Quy tắc nên dựa vào môi trường hơn là ý chí: tắt gợi ý tự động trong trình soạn thảo vào khối giờ sáng, để giấy trên bàn.
- **"Người khác dùng nhiều hơn, mình sẽ tụt lại."** Có thể đúng ở việc thuộc ô giao hẳn, nên hãy giao hẳn chúng. Thời gian tiết kiệm được đem trả cho phần cần giữ.
- **"Thử nghiệm một người không khoa học."** Có ngẫu nhiên hóa, có kế hoạch trước, có giới hạn phạm vi thì đó là khoa học ở quy mô nhỏ.

## Việc mang về

In lịch cho 12 cặp. Viết câu hỏi, biến đo và cách phân tích vào sổ. Bắt đầu cặp thứ nhất trong tuần này.

## Bài tập

1. **(Dễ)** Có 6 cặp, cả 6 hiệu đều dương. $p$-value bằng bao nhiêu? Nếu 5 dương và 1 âm rất nhỏ?
2. **(Trung bình)** Viết bản đăng ký trước cho thử nghiệm của mình theo [biểu mẫu](../thuc-hanh/bieu-mau.md). Nêu ít nhất hai cách mình có thể vô tình phá hỏng nó.
3. **(Khó)** Vì sao phải ghép cặp trước khi tung xu? Mô phỏng tình huống người làm, sau khi biết kết quả tung xu, chuyển việc dễ hơn sang phía AI. Ước lượng bị lệch bao nhiêu?

[Lời giải phần E](../loi-giai/e.md)
