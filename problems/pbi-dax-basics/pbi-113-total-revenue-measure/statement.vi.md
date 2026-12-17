# Measure đầu tiên: Total Revenue

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Mọi báo cáo trong khóa đều dùng lại một measure gốc: tổng của `sales_amount`.

## Yêu cầu

- Định nghĩa `Total Revenue = SUM ( fact_orders[sales_amount] )`.
- Visual hiện measure theo kênh bán (`dim_channel[channel_name]`).

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

