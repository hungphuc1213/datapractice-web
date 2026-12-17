# Ngân sách bảo dưỡng so với chi phí thực tế

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Đội Vận hành có hai bảng: ngân sách bảo dưỡng xe được duyệt theo quận (`maintenance_budget`) và chi phí bảo dưỡng thực tế (`maintenance_spend`), mỗi bảng có tối đa một dòng cho mỗi quận. Có quận đã có ngân sách nhưng chưa chi, có quận đã chi dù chưa từng được cấp ngân sách.

## Dữ liệu

**`maintenance_budget`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `district_name` | TEXT | Quận |
| `budget` | INTEGER | Ngân sách bảo dưỡng được duyệt (USD) |

**`maintenance_spend`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `district_name` | TEXT | Quận |
| `spend` | INTEGER | Chi phí bảo dưỡng thực tế (USD) |

## Yêu cầu

- Lập bảng đối chiếu cho **mọi** quận xuất hiện trong ít nhất một trong hai bảng.
- Khi một quận không có trong một bảng, giá trị tương ứng là 0 (không phải NULL).
- `variance = spend - budget`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `district_name` | Quận (không bao giờ NULL) |
| 2 | `budget` | Ngân sách, 0 nếu không có |
| 3 | `spend` | Chi phí thực tế, 0 nếu không có |
| 4 | `variance` | `spend - budget` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/6 dòng)

| district_name | budget | spend | variance |
|---|---|---|---|
| Greenfield | 80000 | 0 | -80000 |
| Harbor Point | 120000 | 95000 | -25000 |
| Hillcrest | 450000 | 450000 | 0 |
| Old Quarter | 500000 | 560000 | 60000 |
| Riverbend | 300000 | 280000 | -20000 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
