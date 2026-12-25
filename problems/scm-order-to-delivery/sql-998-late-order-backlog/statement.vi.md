# Tuổi của các đơn đang trễ

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Từ đơn hàng đến giao hàng** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Bây giờ là tối 30/6/2026. Quản lý vận hành muốn xem các kiện còn trên đường và chúng đã trễ bao lâu.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `hub` | TEXT | hub |
| `promised_date` | DATE | ngày giao đã hứa với khách |
| `status` | TEXT | 'in_transit', 'delivered' hoặc 'cancelled' |

## Yêu cầu

- Chỉ đơn `in_transit` là đơn đang mở.
- Số ngày trễ = 30/6/2026 − `promised_date`. Đơn hẹn đúng ngày 30/6 **chưa trễ**.
- Các nhóm: chưa trễ (≤ 0), 1 đến 3 ngày, trên 3 ngày. `late_pct` = số trễ / số đang mở × 100, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hub` | hub |
| 2 | `open_orders` | đơn đang đi |
| 3 | `not_late` | còn kịp |
| 4 | `late_1_3` | trễ 1 đến 3 ngày |
| 5 | `late_over_3` | trễ trên 3 ngày |
| 6 | `late_pct` | % trễ |

**Sắp xếp:** Theo `late_pct` giảm dần, rồi `hub` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| hub | open_orders | not_late | late_1_3 | late_over_3 | late_pct |
|---|---|---|---|---|---|
| Hub North | 9 | 1 | 1 | 7 | 88.89 |
| Hub East | 11 | 3 | 0 | 8 | 72.73 |
| Hub South | 11 | 6 | 1 | 4 | 45.45 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
