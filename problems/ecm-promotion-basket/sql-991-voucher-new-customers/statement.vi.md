# Voucher nào mang về khách mới?

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Khuyến mãi và giỏ hàng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Tháng 5 có ba voucher chạy cùng lúc. Team nói mỗi voucher "mang về" hàng trăm khách. Nhiều người trong số đó đã từng mua trước đó.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng (không theo thứ tự ngày) |
| `customer_id` | INTEGER | khách hàng |
| `order_date` | DATE | ngày; mỗi khách tối đa một đơn mỗi ngày |
| `voucher_code` | TEXT | voucher, NULL khi không dùng |
| `discount` | INTEGER | chi phí voucher (VND) |

## Yêu cầu

- Khách là mới ở **đơn đầu tiên theo ngày**, dù có dùng voucher hay không.
- `new_customers` = số đơn dùng voucher này và là đơn đầu của khách; `new_customer_pct` = tỷ lệ trên số đơn của voucher, 2 chữ số.
- `cost_per_new_customer` = **toàn bộ** tiền giảm của voucher / `new_customers`, 0 chữ số, NULL khi không có khách mới.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `voucher_code` | voucher |
| 2 | `orders` | số đơn dùng voucher |
| 3 | `new_customers` | số đơn đầu tiên |
| 4 | `new_customer_pct` | % khách mới |
| 5 | `cost_per_new_customer` | VND mỗi khách mới |

**Sắp xếp:** Theo `voucher_code` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| voucher_code | orders | new_customers | new_customer_pct | cost_per_new_customer |
|---|---|---|---|---|
| HELLO50 | 16 | 4 | 25 | 200000 |
| MAY10 | 15 | 8 | 53.33 | 18750 |
| SHIP0 | 13 | 2 | 15.38 | 162500 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
