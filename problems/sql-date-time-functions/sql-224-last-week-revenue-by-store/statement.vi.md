# Doanh thu tuần qua theo cửa hàng

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Mỗi đơn đặt tại quầy hoặc giao tận nơi là một dòng trong bảng `orders`; đơn bị hủy vẫn nằm trong bảng với status `'cancelled'`. Báo cáo tuần chạy ngày **2026-03-15** và gồm **7 ngày trọn vẹn trước đó**: từ 2026-03-08 00:00:00 đến trước 2026-03-15 00:00:00 (không gồm mốc này).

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

- Chỉ tính đơn **completed** đặt trong khoảng `[2026-03-08 00:00:00, 2026-03-15 00:00:00)`. Chú ý các đơn tối muộn ngày 2026-03-14: chúng nằm trong khoảng; đơn đúng 2026-03-15 00:00:00 thì không.
- `orders`, `revenue` theo cửa hàng; cửa hàng không có đơn trong khoảng thì không hiện.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | tên cửa hàng |
| 2 | `orders` | số đơn hoàn thành trong khoảng |
| 3 | `revenue` | tổng amount |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `store` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| store | orders | revenue |
|---|---|---|
| Harbor Point | 5 | 305000 |
| Lumora Riverside | 2 | 195000 |
| Lumora Central | 1 | 150000 |
| Brightwater Mall | 1 | 85000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
