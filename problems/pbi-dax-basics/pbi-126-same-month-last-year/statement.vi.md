# Cùng kỳ năm trước

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Để đánh giá từng tháng của 2025, team so sánh với cùng tháng năm 2024.

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue`.
- Định nghĩa `Revenue LY = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )`.
- Visual: các tháng của 2025 với `Revenue` và `Revenue LY`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue LY` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

