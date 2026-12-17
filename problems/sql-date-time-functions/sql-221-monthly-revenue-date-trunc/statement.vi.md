# Doanh thu theo tháng với DATE_TRUNC

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Mỗi đơn đặt tại quầy hoặc giao tận nơi là một dòng trong bảng `orders`; đơn bị hủy vẫn nằm trong bảng với status `'cancelled'`.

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
- `month_start`: ngày đầu tháng của `ordered_at`, kiểu **DATE** (ví dụ `2026-01-01`).
- `orders`: số đơn hoàn thành; `revenue`: tổng `amount`.
- Dữ liệu vắt qua năm mới: tháng 12/2025 và tháng 1/2026 là hai tháng khác nhau.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | ngày đầu tháng (DATE) |
| 2 | `orders` | số đơn hoàn thành |
| 3 | `revenue` | tổng amount |

**Sắp xếp:** Theo `month_start` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| month_start | orders | revenue |
|---|---|---|
| 2025-11-01 | 1 | 65000 |
| 2025-12-01 | 9 | 665000 |
| 2026-01-01 | 7 | 590000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
