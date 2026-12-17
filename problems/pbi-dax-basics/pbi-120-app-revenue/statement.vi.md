# Doanh thu kênh App

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Thưởng của team mobile tính theo doanh thu đơn hoàn tất của kênh App, theo năm.

## Yêu cầu

- Định nghĩa `Total Revenue` và `Revenue` (Completed).
- Định nghĩa `App Revenue = CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `App Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

