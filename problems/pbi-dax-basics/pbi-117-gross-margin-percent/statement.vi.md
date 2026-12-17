# Gross Margin %

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

`cost_amount` là giá vốn của từng đơn. Tài chính muốn biết biên lợi nhuận gộp theo % doanh thu, theo category.

## Yêu cầu

- Định nghĩa `Total Revenue` và `Total Cost = SUM ( fact_orders[cost_amount] )`.
- Định nghĩa `Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )` (dạng phân số: 0.28 = 28%).

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Margin %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

