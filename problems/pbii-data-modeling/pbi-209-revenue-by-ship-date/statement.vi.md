# Tính theo ngày đặt hay ngày giao?

> Khóa: **Intermediate Power BI** · Chủ đề: **Data modeling nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Phòng bán hàng tính doanh thu theo ngày đặt, phòng giao nhận tính theo ngày giao, và cứ cuối tháng là hai bên lệch nhau. `fact_orders[ship_date]` có quan hệ **không hoạt động** (inactive) với `dim_date`, nên một trang có thể hiện cả hai số.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**. Tính theo `order_date`.
- `Shipped Revenue`: cùng doanh thu đó nhưng theo `ship_date`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Shipped Revenue` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_orders.ship_date` → `dim_date.date` (**không hoạt động**)

