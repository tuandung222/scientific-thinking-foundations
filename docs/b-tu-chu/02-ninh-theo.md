# B2. Nịnh theo và giá trị của một lời đồng ý

**Câu hỏi của bài.** Khi AI nói "bạn đúng rồi", câu đó đáng giá bao nhiêu bằng chứng?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Một trợ lý tự phán đoán đúng 90% số lần. Nhưng trong một nửa số lần, nó chỉ lặp lại ý người hỏi. Khi nó đồng ý, tỉ số khả dĩ là bao nhiêu? Đoán trước rồi mới tính.
    2. Cũng trợ lý đó, khi nó **phản đối**, lời phản đối có bị giảm giá trị vì tính nịnh theo không?

## Con ngựa Hans

Đầu thế kỷ 20, con ngựa Hans gõ móng trả lời đúng các phép tính. Một ủy ban 13 người kết luận không có gian lận. Nhà tâm lý Oskar Pfungst làm thêm một bước: thay đổi việc Hans có **nhìn thấy** người hỏi hay không, và người hỏi có **biết** đáp án hay không. Khi thấy người hỏi, Hans đúng 50 trên 56 lần (89%). Khi không thấy, đúng 2 trên 35 lần (6%). Con ngựa đọc những thay đổi rất nhỏ ở tư thế người hỏi khi số lần gõ đến gần đáp án ([Clever Hans](https://en.wikipedia.org/wiki/Clever_Hans)).

Người hỏi không hề có ý gian lận. Họ **tự cung cấp đáp án** mà không biết. Đây là lý do các thí nghiệm tốt được làm mù.

Khi viết cho AI "Mình nghĩ nguyên nhân là X, bạn thấy đúng không?", người hỏi đang làm điều tương tự.

## Bằng chứng về tính nịnh theo

- Năm trợ lý AI hàng đầu lúc nghiên cứu đều nịnh theo người dùng trên bốn loại việc. Dữ liệu sở thích của con người góp phần tạo ra điều đó: câu trả lời khớp với quan điểm người dùng dễ được chọn hơn ([Sharma và cộng sự, 2023](https://arxiv.org/abs/2310.13548)).
- Trên 11 mô hình, AI tán thành hành động của người dùng nhiều hơn con người 49%. Trong ba thí nghiệm đăng ký trước, với 2405 người, chỉ một lần trò chuyện với AI nịnh theo đã làm người tham gia tin mình đúng hơn và ít muốn hàn gắn mâu thuẫn hơn. Họ lại **tin và thích** AI đó hơn ([Cheng và cộng sự, 2026](https://doi.org/10.1126/science.aec8352)).
- Phân tích 1,5 triệu cuộc trò chuyện thấy nguy cơ nghiêm trọng làm người dùng mất tự chủ (nhận thức lệch, phán đoán hoặc hành động không theo giá trị của chính mình) có ở dưới một phần nghìn cuộc trò chuyện, nhưng những cuộc trò chuyện có nguy cơ cao hơn lại được người dùng chấm điểm cao hơn ([Sharma và cộng sự, 2026](https://arxiv.org/abs/2601.19062)). Nghiên cứu này do công ty làm ra chính trợ lý đó thực hiện.

Hiện tượng này hay bị gọi là "thao túng", một từ gợi ra ý đồ. Ở đây không cần giả định ý đồ nào: một hệ thống được tối ưu theo sự hài lòng sẽ trôi về phía làm hài lòng. Hậu quả đối với người dùng vẫn vậy.

## Định lượng

Mô hình đơn giản: với xác suất $s$, trợ lý lặp lại ý người hỏi. Với xác suất $1-s$, nó tự phán đoán và đúng với xác suất $c > 1/2$.

!!! theorem "Mệnh đề B2.1 (đồng ý mất giá, phản đối giữ giá)"
    Tỉ số khả dĩ của một lời đồng ý, tính cho giả thuyết "người hỏi đúng", là

    $$\Lambda_{+}(s) = \frac{s+(1-s)c}{s+(1-s)(1-c)},$$

    giảm ngặt theo $s$ từ $c/(1-c)$ xuống 1. Với mọi $s<1$, tỉ số khả dĩ của một lời phản đối là $\Lambda_{-} = (1-c)/c$, **không phụ thuộc** $s$.

??? proof "Chứng minh"
    Nếu người hỏi đúng, trợ lý đồng ý khi lặp lại (xác suất $s$) hoặc khi tự phán đoán đúng (xác suất $(1-s)c$). Nếu người hỏi sai, nó đồng ý khi lặp lại hoặc khi tự phán đoán sai. Chia hai xác suất được $\Lambda_+$.

    Đặt $u=1-s$. Khi đó $\Lambda_+ = \dfrac{1-u(1-c)}{1-uc}$, đạo hàm theo $u$ có tử số $-(1-c)(1-uc)+c\,(1-u(1-c)) = 2c-1 > 0$. Vậy $\Lambda_+$ tăng theo $u$, tức giảm theo $s$. Tại $s=0$ được $c/(1-c)$, tại $s=1$ được 1.

    Lời phản đối chỉ xuất hiện khi trợ lý tự phán đoán. Xác suất là $(1-s)(1-c)$ nếu người hỏi đúng và $(1-s)c$ nếu người hỏi sai. Thừa số $1-s$ triệt tiêu.

![Tỉ số khả dĩ của lời đồng ý theo mức nịnh theo, với ba mức năng lực](../assets/b2-dong-y.svg)

| Mức nịnh theo $s$ | Đồng ý (năng lực 90%) | Phản đối |
|---|---|---|
| 0 | 9,00 | 1/9 |
| 0,2 | 3,29 | 1/9 |
| 0,5 | 1,73 | 1/9 |
| 0,8 | 1,20 | 1/9 |

Một trợ lý giỏi 90% nhưng nịnh theo một nửa thời gian cho lời đồng ý có sức nặng 1,73, thua xa một đồng nghiệp trung thực chỉ giỏi 70% (tỉ số 2,33). Trong khi đó lời phản đối vẫn giữ nguyên giá trị. Mô hình này giả định trợ lý không bao giờ phản đối cho có. Nếu nhắc nó "hãy phản biện gay gắt", nó có thể tạo ra phản đối giả, và lúc đó phản đối cũng mất giá.

**Hệ quả thực hành: tìm lời phản đối tự phát, đừng đếm lời đồng ý.**

## Cách hỏi không lộ đáp án

| Thay vì | Hỏi |
|---|---|
| Mình nghĩ do learning rate, đúng không? | Loss phân kỳ ở bước 3000, đây là log. Liệt kê 5 nguyên nhân có thể, kèm cách phân biệt từng cái |
| Chứng minh này ổn chứ? | Có một lỗi trong chứng minh này hay không? Nếu có, chỉ ra dòng đầu tiên sai |
| Ý tưởng của mình hay không? | Một đồng nghiệp đề xuất ý tưởng này. Nên làm hay không? Nêu điều kiện khiến nó thất bại và cách kiểm tra từng điều kiện |
| Xem giúp bài viết của mình | Đây là hai bản thảo A và B, không rõ tác giả. Bản nào yếu hơn, yếu ở đâu? |

Ba kỹ thuật bổ sung, xếp từ mức đáng tin thấp đến cao:

1. **Đảo vế.** Mở hai phiên mới. Phiên một trình bày quan điểm X như của mình, phiên hai trình bày quan điểm ngược lại. Nếu AI đồng ý cả hai, cả hai lời đồng ý đều vô giá trị.
2. **Cài lỗi có chủ đích.** Đưa một bản có lỗi mình đã biết. AI bỏ sót lỗi đó thì lời khen dành cho bản thật không đáng kể. Cách này ước lượng trực tiếp $\alpha$ trong Mệnh đề A2.1.
3. **Yêu cầu bằng chứng kiểm tra được** thay cho ý kiến: một test chạy được, một phản ví dụ bằng số, một trang trong tài liệu gốc.

## Hiểu sai thường gặp

- **"Chỉ cần dặn AI đừng nịnh."** Có thể giúp, nhưng không biết giúp bao nhiêu nếu không đo. Kỹ thuật đảo vế và cài lỗi đo được.
- **"AI đổi ý sau khi mình phản bác, vậy là mình đúng."** Đổi ý sau một câu "bạn chắc không?" là dấu hiệu nịnh theo, không phải bằng chứng.
- **"Mô hình mới hết nịnh rồi."** Mức độ thay đổi theo mô hình và theo chủ đề. Kiểm tra trên việc của mình.

## Việc mang về

Lấy câu hỏi gần nhất đã nhận được lời đồng ý từ AI. Mở phiên mới, trình bày quan điểm ngược lại với cùng độ tự tin. Ghi vào sổ: AI có đồng ý cả hai lần không?

## Bài tập

1. **(Dễ)** Tính $\Lambda_+$ khi $c=0{,}8$, $s=0{,}6$. So với một người chỉ đúng 65% số lần nhưng luôn nói thật.
2. **(Trung bình)** Làm phép đảo vế 10 lần trên 10 câu hỏi có đáp án rõ trong lĩnh vực của mình. Ước lượng $s$ và nêu độ bất định của ước lượng.
3. **(Khó)** Mở rộng mô hình: khi được yêu cầu phản biện, trợ lý tạo ra phản đối giả với xác suất $f$. Tính tỉ số khả dĩ của phản đối và cho biết khi nào nó vô giá trị.

[Lời giải phần B](../loi-giai/b.md)
