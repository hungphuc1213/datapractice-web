# Nhãn báo cáo theo quý

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Mỗi đơn đặt tại quầy hoặc giao tận nơi là một dòng trong bảng `orders`; đơn bị hủy vẫn nằm trong bảng với status `'cancelled'`. Bộ slide tài chính ghi kỳ dạng `2025-Q4`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | mã đơn |
| `store` | TEXT | tên cửa hàng |
| `channel` | TEXT | 'in_store' hoặc 'delivery' |
| `ordered_at` | TIMESTAMP | ngày giờ đặt đơn |
| `delivered_at` | TIMESTAMP | thời điểm giao xong; NULL với đơn tại quầy và đơn bị hủy |
| `status` | TEXT | 'completed' hoặc 'cancelled' |
| `amount` | INTEGER | giá trị đơn (VND) |

## Yêu cầu

- Chỉ tính đơn **completed**.
- `quarter_label`: năm và quý của `ordered_at` dạng `YYYY-Qn`, ví dụ `2025-Q4`, `2026-Q1` (`TO_CHAR(ordered_at, 'YYYY-"Q"Q')`).
- `first_day`: ngày đầu quý, kiểu DATE.
- `orders`, `revenue` theo quý.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `quarter_label` | YYYY-Qn |
| 2 | `first_day` | ngày đầu quý |
| 3 | `orders` | số đơn hoàn thành |
| 4 | `revenue` | tổng amount |

**Sắp xếp:** Theo `first_day` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| quarter_label | first_day | orders | revenue |
|---|---|---|---|
| 2025-Q3 | 2025-07-01 | 3 | 220000 |
| 2025-Q4 | 2025-10-01 | 9 | 610000 |
| 2026-Q1 | 2026-01-01 | 6 | 505000 |
| 2026-Q2 | 2026-04-01 | 1 | 85000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
