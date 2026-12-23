# E2. Kiểm chứng đầu ra của AI

**Câu hỏi của bài.** Kiểm tra cái gì, bằng cách nào, và vì sao hỏi thêm một AI khác thường không đủ?

!!! predict "Làm trước khi đọc (10 phút, không dùng AI)"
    1. Mỗi mô hình phán đoán đúng 80%. Mười mô hình khác nhau cùng nói "chứng minh này đúng". Tỉ lệ cược tăng lên bao nhiêu lần?
    2. Khi hai mô hình ngôn ngữ cùng sai một câu trắc nghiệm, chúng chọn **cùng một** đáp án sai trong bao nhiêu phần trăm trường hợp?

## Nguyên tắc kiểm tra

Ưu tiên kiểm tra bằng thứ không phải ý kiến. Xếp từ mạnh đến yếu:

1. **Máy kiểm chứng hình thức:** chứng minh trong Lean, trình biên dịch, bộ giải ràng buộc. Phải tự kiểm tra rằng **mệnh đề được phát biểu đúng ý**.
2. **Thực nghiệm:** chạy code, thử số, đo lại, so với trường hợp đã biết đáp án.
3. **Nguồn gốc:** mở tài liệu gốc, tìm đúng câu.
4. **Tính nhất quán nội bộ:** thứ nguyên, trường hợp giới hạn, tổng các phần.
5. **Ý kiến của một người am hiểu.**
6. **Ý kiến của một AI khác.**
7. **Độ tự tin trong giọng văn.** Không có giá trị.

Cách kiểm tra tiện tay nhất thường chỉ ở mức 6 và 7. Mục tiêu của bài là chuyển lên mức 1 đến 4.

## Đồng thuận giữa các mô hình

Mười ý kiến độc lập là bằng chứng rất mạnh. Mười ý kiến **cùng nguồn** thì không. Các mô hình ngôn ngữ học từ dữ liệu chồng lấn nhau. Một đánh giá trên hơn 350 mô hình thấy lỗi của chúng tương quan rõ rệt. Trên một bảng xếp hạng, khi cả hai mô hình cùng sai, chúng chọn cùng đáp án sai trong 60% trường hợp. Mô hình càng lớn và càng chính xác thì lỗi càng tương quan, kể cả khi khác kiến trúc và khác nhà cung cấp ([Kim và cộng sự, 2025](https://arxiv.org/abs/2506.07962)).

Mô hình đơn giản: có $k$ người phản biện, mỗi người đúng với xác suất $c>1/2$. Với xác suất $\rho$, tất cả dùng **chung** một phán đoán. Với xác suất $1-\rho$, họ phán đoán độc lập.

!!! theorem "Mệnh đề E2.1 (trần của sự đồng thuận)"
    Với mọi $\rho>0$, khi $k\to\infty$, tỉ số khả dĩ của việc cả $k$ người cùng nói "đúng" tiến về $\dfrac{c}{1-c}$, tức là bằng giá trị của **một** người phản biện. Khi $\rho=0$, tỉ số này bằng $\left(\dfrac{c}{1-c}\right)^k$ và tăng không giới hạn.

??? proof "Chứng minh"
    Xác suất tất cả nói "đúng" là $\rho c+(1-\rho)c^k$ nếu điều đang xét đúng, và $\rho(1-c)+(1-\rho)(1-c)^k$ nếu sai. Khi $k\to\infty$, cả $c^k$ và $(1-c)^k$ về 0, còn lại $\rho c / (\rho(1-c)) = c/(1-c)$. Khi $\rho=0$, tỉ số là $c^k/(1-c)^k$.

![Tỉ số khả dĩ theo số mô hình đồng ý: tăng vọt khi độc lập, quay về mức của một mô hình khi có phần dùng chung](../assets/e2-nhat-tri.svg)

| Số mô hình cùng nói "đúng" | Độc lập hoàn toàn | Dùng chung 30% | Dùng chung 60% |
|---|---|---|---|
| 1 | 4 | 4,0 | 4,0 |
| 3 | 64 | 9,1 | 5,6 |
| 10 | khoảng 1 triệu | 5,3 | 4,4 |

*Mỗi mô hình đúng 80%.*

Trả lời câu dự đoán số 1: với mức dùng chung 60%, mười mô hình đồng thuận chỉ nhân tỉ lệ cược lên 4,4 lần, gần như bằng một mô hình. Có một chi tiết ngược trực giác trong bảng: từ 3 lên 10 mô hình, giá trị của sự nhất trí **giảm**. Lý do là khi có rất nhiều phiếu giống hệt nhau, cách giải thích "tất cả dùng chung một nguồn" trở nên hợp lý hơn.

**Hệ quả:** thay vì thêm mô hình, hãy thêm **loại** kiểm tra. Một phép thử số cộng một ý kiến thường có giá trị hơn mười ý kiến cùng nguồn.

## Quy trình theo loại đầu ra

**Trích dẫn.** Ba tầng ở bài [C2](../c-thiet-ke/02-doc-tai-lieu.md). Hai tầng đầu giao cho máy.

**Code.**

1. Tự viết tiêu chí chấp nhận trước khi xem code.
2. Chạy trên một trường hợp nhỏ tính được bằng tay.
3. **Cài lỗi:** cố ý sửa sai một dòng quan trọng. Nếu test vẫn qua, bộ test không canh được dòng đó.
4. Đọc những dòng xử lý ngoại lệ, giá trị thiếu và giá trị mặc định.

**Chứng minh toán.**

1. Kiểm tra mệnh đề được chứng minh có đúng là mệnh đề cần chứng minh không.
2. Thử số với giá trị ngẫu nhiên và giá trị biên.
3. Tìm bước có chữ "dễ thấy", "tương tự", "không mất tính tổng quát".
4. Tự chứng minh lại bước khó nhất với tài liệu đã đóng.

**Tóm tắt tài liệu.**

1. Tìm điều kiện và giới hạn bị mất.
2. Đối chiếu mọi con số với bản gốc.
3. Hỏi: có điều gì trong tóm tắt mà bản gốc **không** nói?

**Phân tích số liệu.**

1. Đếm số dòng trước và sau mỗi bước.
2. Tính lại một con số chính bằng công cụ khác.
3. Chạy trên dữ liệu giả lập có đáp án biết trước.

## Đúng kỹ thuật và đúng ý định

Trong nghiên cứu về các bài toán Erdős ở bài [A1](../a-nen-tang/01-hoc-lai-tu-duy.md), 31,5% lời giải đúng về kỹ thuật, chỉ 6,5% đúng với ý định câu hỏi. Khoảng cách này đến từ các lời giải trả lời một cách hiểu hợp lệ nhưng tầm thường của đề bài. Không test nào tự phát hiện được nó, vì test cũng viết theo cách hiểu đó.

Vì thế câu hỏi kiểm tra đầu tiên luôn là: **đây có phải là câu trả lời cho câu mình thật sự muốn hỏi không?** Câu này người hỏi phải tự trả lời.

## Soát lời giải thích của AI

Phần suy luận mà mô hình viết ra không đảm bảo là lý do thật dẫn đến đáp án. Khi được cài gợi ý thiên lệch, mô hình đổi đáp án và viết lý lẽ hợp lý mà không nhắc đến gợi ý ([Turpin và cộng sự, 2023](https://arxiv.org/abs/2305.04388)). Do đó đọc lời giải thích để **tìm bước kiểm tra được**, không để đánh giá xem nó nghe có lý không.

## Hiểu sai thường gặp

- **"Hỏi lại chính nó 'bạn chắc không' là một cách kiểm tra."** Đó là đo mức nịnh theo (bài [B2](../b-tu-chu/02-ninh-theo.md)).
- **"Dùng mô hình của hãng khác thì độc lập."** Độc lập hơn, chưa phải độc lập. Xem Kim và cộng sự.
- **"Test qua hết là đúng."** Test do cùng một AI viết có thể sai cùng một chỗ với code. Mệnh đề [A2.1](../a-nen-tang/02-tuyen-bo-bang-chung.md): cần biết xác suất test vẫn qua khi code sai.

## Việc mang về

Lấy một đầu ra của AI đang được dùng trong đề tài. Ghi lại nó đã được kiểm tra ở mức nào trong bảy mức. Nâng lên ít nhất một mức trong hôm nay.

## Bài tập

1. **(Dễ)** Xếp hạng độ mạnh: ba mô hình đồng ý; một phản ví dụ bằng số; một test qua; một trang trong sách giáo khoa.
2. **(Trung bình)** Làm [hồ sơ 4](../thuc-hanh/index.md) về hội đồng mười mô hình.
3. **(Khó)** Dùng `unanimous_ratio` với $c=0{,}8$, tìm số người phản biện $k$ làm tỉ số lớn nhất khi $\rho=0{,}1$ và $\rho = 0{,}3$. Giải thích vì sao thêm người nữa lại làm giảm giá trị của sự nhất trí.

[Lời giải phần E](../loi-giai/e.md)
