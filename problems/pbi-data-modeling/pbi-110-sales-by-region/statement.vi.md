# Doanh số theo vùng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Data Modeling cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Mô hình của UrbanCart là star schema: `fact_orders` ở giữa, xung quanh là `dim_customer`, `dim_product`, `dim_channel` và `dim_date`, nối theo quan hệ một-nhiều. Giám đốc kinh doanh miền Nam muốn xem tổng doanh số theo vùng.

## Yêu cầu

- Định nghĩa `Total Revenue = SUM ( fact_orders[sales_amount] )` (mọi status).
- Visual nhóm measure theo `dim_customer[region]`: bộ lọc đi tới `fact_orders` qua relationship.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

