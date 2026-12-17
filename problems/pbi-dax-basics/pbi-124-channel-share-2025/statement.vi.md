# Tỷ trọng kênh bán năm 2025

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

UrbanCart trả hoa hồng cho doanh số trên Marketplace. Tài chính cần tỷ trọng của từng kênh trong doanh thu hoàn tất 2025.

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue`.
- Định nghĩa `Channel %` theo cùng mẫu với tỷ trọng vùng, trên `dim_channel`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Channel %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

