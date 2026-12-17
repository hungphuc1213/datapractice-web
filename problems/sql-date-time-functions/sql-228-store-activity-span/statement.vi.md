# Khoảng hoạt động của cửa hàng

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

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
- Theo cửa hàng: `first_day` và `last_day` = ngày (DATE) đầu tiên và cuối cùng có đơn hoàn thành.
- `span_days`: số ngày lịch từ `first_day` đến `last_day` **tính cả hai đầu** (cùng một ngày → 1).
- `active_days`: số ngày khác nhau có ít nhất một đơn hoàn thành.
- `orders_per_active_day`: số đơn hoàn thành / active_days, làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | tên cửa hàng |
| 2 | `first_day` | ngày đầu có đơn |
| 3 | `last_day` | ngày cuối có đơn |
| 4 | `span_days` | số ngày từ đầu đến cuối, tính cả hai đầu |
| 5 | `active_days` | số ngày có đơn |
| 6 | `orders_per_active_day` | số đơn / active_days, 2 chữ số |

**Sắp xếp:** Theo `store` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| store | first_day | last_day | span_days | active_days | orders_per_active_day |
|---|---|---|---|---|---|
| Brightwater Mall | 2025-12-02 | 2026-01-30 | 60 | 5 | 1 |
| Harbor Point | 2025-11-20 | 2026-01-11 | 53 | 6 | 1.17 |
| Lumora Central | 2025-12-01 | 2025-12-30 | 30 | 4 | 1 |
| Lumora Riverside | 2025-12-19 | 2026-01-22 | 35 | 3 | 1 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
