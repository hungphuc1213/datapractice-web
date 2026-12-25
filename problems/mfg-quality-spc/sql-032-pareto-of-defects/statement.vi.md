# Pareto các loại lỗi

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Chất lượng và SPC** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Team chất lượng muốn thôi xử lý mọi thứ cùng lúc. Hãy chỉ ra những lỗi nào tạo nên 80% đầu tiên.

## Dữ liệu

**`defects`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `defect_id` | INTEGER | lần lỗi |
| `defect_type` | TEXT | loại lỗi |
| `found_on` | DATE | ngày phát hiện |

## Yêu cầu

- Xếp theo số lần lỗi, lớn nhất trước; bằng nhau thì theo bảng chữ cái.
- `cumulative_pct` = tổng cộng dồn / tổng số lỗi × 100. Hai tỷ lệ đều 1 chữ số.
- `priority` = `Focus` khi tỷ trọng cộng dồn **trước** dòng đó còn dưới 80%, nên loại lỗi vượt mốc 80% vẫn thuộc nhóm này. Còn lại là `Later`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `defect_type` | loại lỗi |
| 2 | `cases` | số lần |
| 3 | `share_pct` | tỷ trọng |
| 4 | `cumulative_pct` | tỷ trọng cộng dồn |
| 5 | `priority` | Focus hoặc Later |

**Sắp xếp:** Theo `cases` giảm dần, rồi `defect_type`.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| defect_type | cases | share_pct | cumulative_pct | priority |
|---|---|---|---|---|
| Scratched paint | 23 | 40.4 | 40.4 | Focus |
| Loose bolt | 14 | 24.6 | 64.9 | Focus |
| Crooked wheel | 10 | 17.5 | 82.5 | Focus |
| Wrong label | 5 | 8.8 | 91.2 | Later |
| Bent rim | 3 | 5.3 | 96.5 | Later |
| Missing reflector | 2 | 3.5 | 100 | Later |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
