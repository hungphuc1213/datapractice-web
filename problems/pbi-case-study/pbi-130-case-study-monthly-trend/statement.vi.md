# Case study 2: xu hướng theo tháng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chia sẻ & Case study** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Phần giữa trang Sales Overview là line chart doanh thu theo tháng năm 2025, đường của năm trước và mức tăng trưởng trong tooltip.

## Yêu cầu

- Định nghĩa `Revenue`, `Revenue LY` và `Revenue YoY %` (đơn Completed).
- Visual: các tháng của 2025.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue LY`, `Revenue YoY %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

