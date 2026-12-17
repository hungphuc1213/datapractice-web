# Tỷ lệ hủy đơn

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Vận hành theo dõi tỷ lệ đơn bị hủy, theo kênh bán.

## Yêu cầu

- Định nghĩa `Total Orders` và `Cancelled Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )`.
- Định nghĩa `Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Cancellation Rate` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

