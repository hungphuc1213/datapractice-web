# Từ GMV đến net revenue

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Bán lẻ online kiếm tiền thế nào** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Team marketing ăn mừng theo GMV, còn Finance chỉ ghi nhận số tiền khách thật sự trả. CEO muốn xem hai con số cạnh nhau cho từng kênh bán.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `channel` | TEXT | kênh bán |
| `status` | TEXT | 'delivered', 'returned' hoặc 'cancelled' |
| `gross_amount` | INTEGER | giá trị theo giá niêm yết (VND) |
| `voucher` | INTEGER | voucher do Lumo Mart chi trả (VND) |

**`refunds`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `refund_id` | INTEGER | lần hoàn tiền |
| `order_id` | INTEGER | đơn được hoàn; một đơn có thể có nhiều lần hoàn |
| `amount` | INTEGER | số tiền hoàn (VND) |

## Yêu cầu

- `gmv` = `gross_amount` của **mọi** đơn đã đặt, kể cả đơn hủy.
- `net_revenue` = (`gross_amount` − `voucher`) của các đơn **không bị hủy**, trừ **toàn bộ** tiền hoàn của các đơn đó.
- `net_to_gmv_pct` = `net_revenue` / `gmv` × 100, 2 chữ số thập phân.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh bán |
| 2 | `gmv` | tổng giá trị hàng đặt |
| 3 | `net_revenue` | doanh thu giữ lại |
| 4 | `net_to_gmv_pct` | % GMV giữ lại |

**Sắp xếp:** Theo `gmv` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| channel | gmv | net_revenue | net_to_gmv_pct |
|---|---|---|---|
| Website | 8890000 | 3880000 | 43.64 |
| App | 4880000 | 3010000 | 61.68 |
| Social | 4810000 | 4300000 | 89.4 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
