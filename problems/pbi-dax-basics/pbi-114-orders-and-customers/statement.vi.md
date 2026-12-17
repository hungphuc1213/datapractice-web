# Đếm đơn hàng và khách hàng

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Hai câu hỏi đầu tiên của CEO: ta nhận bao nhiêu đơn, và bao nhiêu khách hàng khác nhau đã mua?

## Yêu cầu

- Định nghĩa `Total Orders = COUNTROWS ( fact_orders )`.
- Định nghĩa `Customers = DISTINCTCOUNT ( fact_orders[customer_id] )`.
- Visual hiện cả hai theo năm.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Total Orders`, `Customers` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

