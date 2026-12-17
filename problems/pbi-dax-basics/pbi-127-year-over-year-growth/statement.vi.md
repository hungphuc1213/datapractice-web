# Tăng trưởng so với cùng kỳ (YoY)

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Báo cáo năm mở đầu bằng một con số: doanh thu đơn hoàn tất tăng bao nhiêu so với năm trước?

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue`, `Revenue LY`.
- Định nghĩa `Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )`; visual hiện measure theo năm.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Revenue YoY %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

