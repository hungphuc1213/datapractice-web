# Tỷ trọng doanh thu theo category

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Hội đồng quản trị hỏi mỗi category chiếm bao nhiêu phần trăm doanh thu đơn hoàn tất.

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue` (Completed).
- Định nghĩa `Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Revenue % of Total` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

