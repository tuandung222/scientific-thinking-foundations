# Scientific Thinking Foundations

Giáo trình tiếng Việt về tư duy nghiên cứu khoa học, viết cho thời điểm mà AI làm được ngày càng nhiều phần việc nghiên cứu và người dùng dễ bị dẫn dắt, dễ lệ thuộc.

Mục tiêu: đặt được câu hỏi của mình, thiết kế được phép thử cho nó, biết khi nào nên tin một kết quả, và dùng AI mà năng lực vẫn tăng.

- **20 bài trong 5 phần:** nền tảng, tự chủ nhận thức, thiết kế nghiên cứu, thực thi và kiểm chứng, làm khoa học cùng AI. Mỗi bài có phần làm trước khi đọc, hiểu sai thường gặp, một việc mang về và ba bài tập có lời giải.
- **12 mệnh đề có chứng minh và test cùng số hiệu.** Mệnh đề B2.1 nằm ở `test_B2_1_*`. Các con số mô phỏng trong bài cũng được test.
- **5 hồ sơ phản biện.** Báo cáo nghe hợp lý, có lỗi nặng, chạy được bằng code.
- **Lộ trình 12 tuần** gắn với một đề tài nhỏ, kèm biểu mẫu để chép.
- **Danh mục tài liệu ghi rõ mức đã đọc** và các thông báo đính chính sau xuất bản.

## Bắt đầu

Cần Python 3.11 đến 3.13 và [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync
```

Xem giáo trình tại http://127.0.0.1:8000/scientific-thinking-foundations/:

```bash
uv run mkdocs serve
```

Kiểm chứng mệnh đề và số liệu:

```bash
uv run pytest
```

## Công cụ nhỏ

Trò chơi 2-4-6 của Wason (bài C3):

```bash
uv run python -m scithink.wason 1
```

Chấm sổ dự đoán (bài A3), tệp CSV cần cột `xac_suat` và `ket_qua`:

```bash
uv run python -m scithink.calibration so-du-doan.csv
```

Tạo lịch tự thử nghiệm 12 cặp với seed 2026 (bài E3):

```bash
uv run python -m scithink.selftrial 12 2026
```

Đối chiếu một danh mục tài liệu dạng bảng Markdown với Crossref và arXiv (bài C2, cần mạng):

```bash
uv run python -m scithink.references docs/phu-luc/tai-lieu.md
```

## Cấu trúc

```text
docs/              bài giảng (MkDocs), thực hành, lời giải, phụ lục
ho-so/             năm hồ sơ để phản biện
src/scithink/      mô phỏng và công cụ, chỉ dùng numpy và scipy
tests/             test cho mệnh đề, số liệu và quy ước biên soạn
scripts/ve_hinh.py vẽ lại các hình
```

## Báo lỗi

Giáo trình này cũng là một nguồn cần được kiểm tra. Khi thấy một khẳng định mạnh hơn bằng chứng, hãy mở issue kèm nguồn hoặc đoạn code tái hiện.

## Giấy phép

[CC BY 4.0](LICENSE). Các bài được trích dẫn thuộc về tác giả của chúng, danh sách ở [docs/phu-luc/tai-lieu.md](docs/phu-luc/tai-lieu.md).
