# Cách học

## Quy trình cho mỗi bài

Mỗi bài cần khoảng hai giờ, chia hai buổi.

1. **Làm phần khởi động trước khi đọc.** Viết ra giấy hoặc sổ tay, kèm mức tự tin. Đóng AI. Phần này tạo điểm tựa cho kiến thức mới, và cho biết mình đang tin điều gì.
2. **Đọc bài, dừng ở các con số.** Với mỗi con số, hỏi nó thuộc loại bằng chứng nào trong bảng bên dưới.
3. **Làm "Việc mang về" trong vòng 48 giờ.** Đây là phần quan trọng nhất của bài. Đọc mà không làm thì chỉ tạo thêm ảo giác hiểu biết.
4. **Làm ít nhất một bài tập mức Trung bình.** Viết xong mới mở lời giải.
5. **Một tuần sau, kể lại ý chính trong ba phút** mà không nhìn tài liệu.

## Quy tắc dùng AI trong lúc học

| Được | Không |
|---|---|
| Nhờ chất vấn lời giải thích của mình | Nhờ làm phần khởi động |
| Nhờ phản biện bài đã viết xong | Nhờ tóm tắt bài thay cho việc đọc |
| Nhờ giải thích một thuật ngữ, rồi đối chiếu | Nhờ làm hồ sơ phản biện ở lượt đầu |

Lý do nằm ở bài [B4](b-tu-chu/04-y-lai.md): phần khó là phần tạo ra năng lực.

## Loại bằng chứng

Giáo trình trộn nhiều loại phát biểu. Cần phân biệt chúng khi đọc:

| Loại | Nhận ra bằng | Cách nghi ngờ |
|---|---|---|
| **Mệnh đề** | Đánh số, có chứng minh và test | Giả định có khớp với thực tế không? |
| **Mô phỏng** | Có tên hàm trong `src/scithink` | Đổi tham số thì kết luận có đổi không? |
| **Thử nghiệm ngẫu nhiên** | Dẫn nguồn, có chia nhóm **ngẫu nhiên** | Ai tham gia, công cụ nào, đo sau bao lâu? |
| **Quan sát, khảo sát** | Dẫn nguồn, không chia nhóm ngẫu nhiên | Biến gây nhiễu nào? |
| **Lập luận, khuyến nghị** | Không có nguồn, hoặc ghi rõ là lập luận | Có phản ví dụ không? |

Các bảng quy trình, lịch giữ kỹ năng và lộ trình thuộc loại cuối. Chúng được suy ra từ những loại trên, nhưng chưa được thử nghiệm khi gộp lại.

## Áp dụng giáo trình cho chính nó

Repo này cũng là một nguồn cần được kiểm tra. Ba cách:

1. [Danh mục tài liệu](phu-luc/tai-lieu.md) ghi mức đã đọc của từng nguồn. Những nguồn ở mức "tóm tắt" hoặc "thứ cấp" cần được mở ra trước khi trích dẫn lại.
2. Các con số mô phỏng chính chạy lại được bằng `uv run pytest`. Một vài con số trong lời giải chưa có test.
3. Tìm một khẳng định không có bằng chứng tương xứng, rồi mở issue.

## Chạy code

```bash
uv sync
```

```bash
uv run pytest
```

```bash
uv run python -m scithink.wason 1
```

Khi cần đối chiếu mệnh đề với test, tìm theo số hiệu: Mệnh đề B2.1 nằm ở `test_B2_1_*`.

## Bài đo ban đầu

Làm trong 45 phút trước khi bắt đầu, không dùng AI. Giữ bài làm lại để so ở tuần 12.

1. Viết câu hỏi nghiên cứu của mình và điều kiện khiến mình bỏ nó.
2. Chọn một bài báo chưa đọc. Trong 25 phút, viết tuyên bố chính, bằng chứng chính, và ba điểm yếu.
3. Một phương pháp mới cao hơn baseline 1,5 điểm trên một bộ dữ liệu, 3 seed. Viết bốn cách giải thích khác ngoài "phương pháp tốt hơn".
4. Nêu ba việc mình không còn làm được nếu thiếu AI.

??? tip "Cách đọc kết quả"
    - Câu 1 không viết được điều kiện bỏ: đọc kỹ A2 và C1.
    - Câu 2 không tìm đủ ba điểm yếu: ưu tiên phần C và D2.
    - Câu 3 dưới bốn cách: ưu tiên C3 và D2.
    - Câu 4 có việc thuộc loại **phán đoán**: đọc phần B trước phần C.
