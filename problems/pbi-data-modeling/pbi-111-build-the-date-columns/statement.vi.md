# Tạo các cột cho bảng Date

> Khóa: **Power BI Fundamentals** · Chủ đề: **Data Modeling cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Ở bài này `dim_date` chỉ có cột `date` (mỗi ngày của 2024-2025 một dòng, đã mark as date table). Tài chính báo cáo theo năm và quý, nên bảng Date cần thêm các cột đó.

## Yêu cầu

- Thêm calculated column `dim_date[year] = YEAR ( dim_date[date] )`.
- Thêm `dim_date[quarter]` chứa `Q1` ... `Q4` (`"Q" & QUARTER ( dim_date[date] )`).
- Định nghĩa `Total Revenue` (mọi status): visual hiện measure theo năm và quý.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]`, `dim_date[quarter]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

Ở bài này `dim_date` chỉ có cột `date`.

