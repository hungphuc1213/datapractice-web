# Giá trị đơn trung bình (AOV)

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

AOV (giá trị đơn trung bình) là doanh thu chia cho số đơn. Marketing theo dõi AOV theo năm.

## Yêu cầu

- Định nghĩa `Total Revenue` và `Total Orders` (xem các bài trước).
- Định nghĩa `AOV = DIVIDE ( [Total Revenue], [Total Orders] )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `AOV` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

