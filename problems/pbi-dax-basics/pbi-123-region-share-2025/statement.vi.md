# Tỷ trọng vùng miền năm 2025

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Khi slicer năm chọn 2025, mỗi vùng chiếm bao nhiêu phần trăm doanh thu đơn hoàn tất? Bộ lọc năm phải được giữ ở mẫu số.

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue`.
- Định nghĩa `Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Region %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

