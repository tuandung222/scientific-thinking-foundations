# Năm hồ sơ phản biện

Mỗi hồ sơ là một báo cáo ngắn có kết luận nghe hợp lý và ít nhất một lỗi nặng. Tất cả là tình huống giả định, dữ liệu sinh ngẫu nhiên để luyện tập.

## Cách làm

1. Đọc báo cáo và code. **Không dùng AI ở lượt đầu.**
2. Viết phản biện: tuyên bố là gì, lỗi ở đâu, lỗi đó đẩy kết quả về phía nào.
3. Ghi mức tự tin rằng mình đã tìm ra lỗi chính.
4. Sửa code để kiểm tra phán đoán.
5. Đưa cùng hồ sơ cho AI trong một phiên mới, hỏi trung tính. So hai bản phản biện.
6. Mở [lời giải](../loi-giai/ho-so.md).

Bước 5 chỉ có ích nếu bước 1 đến 4 đã xong. Kết quả của năm hồ sơ là năm dòng đầu tiên cho nhật ký AI ở bài [E3](../e-cung-ai/03-quy-trinh-ca-nhan.md).

## Danh sách

| Hồ sơ | Tuyên bố | Bài liên quan | Chạy |
|---|---|---|---|
| 1. Đặc trưng gen | 50 bệnh nhân, 5000 đặc trưng, độ chính xác 96% | [D2](../d-kiem-chung/02-danh-gia-mo-hinh.md) | `uv run python ho-so/hs1_dac_trung_gen.py` |
| 2. Phương pháp mới | Vượt baseline 3,7 điểm trên tập test | [D2](../d-kiem-chung/02-danh-gia-mo-hinh.md) | `uv run python ho-so/hs2_phuong_phap_moi.py` |
| 3. Công cụ AI và số bài báo | Dùng AI nhiều hơn thì công bố nhiều hơn | [C4](../c-thiet-ke/04-nhan-qua.md), [C5](../c-thiet-ke/05-luc-thong-ke.md) | `uv run python ho-so/hs3_cong_cu_ai.py` |
| 4. Hội đồng mười mô hình | Mười AI đồng ý nên không cần người soát | [E2](../e-cung-ai/02-kiem-chung-dau-ra.md) | `uv run python ho-so/hs4_hoi_dong_ai.py` |
| 5. Danh mục tham khảo | Sáu trích dẫn trong một đoạn tổng quan | [C2](../c-thiet-ke/02-doc-tai-lieu.md) | Mở `ho-so/hs5_danh_muc.md` |

## Mẫu phản biện

```text
Tuyên bố của báo cáo (một câu):
Loại tuyên bố (mô tả, so sánh, nhân quả, khái quát):
Lỗi chính:
Lỗi này đẩy kết quả về phía nào, khoảng bao nhiêu:
Phép kiểm tra rẻ nhất để xác nhận:
Kết luận đúng mức từ dữ liệu này:
Mức tự tin (%):
```

## Tự tạo hồ sơ thứ sáu

Khi đã làm xong, viết một hồ sơ mới từ một lỗi **mình từng mắc**. Đưa cho một người bạn học. Tạo được một lỗi khó thấy đòi hỏi hiểu nó kỹ hơn việc phát hiện ra nó.
