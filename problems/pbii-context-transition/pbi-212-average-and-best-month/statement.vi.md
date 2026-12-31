# Tháng trung bình và tháng cao nhất

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Để lên kế hoạch nhập hàng, các quản lý ngành hàng hỏi: một tháng bình thường của năm 2025 bán được bao nhiêu, và tháng cao nhất đạt bao nhiêu.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Avg Monthly Revenue`: trung bình của `Revenue` theo tháng.
- `Best Month Revenue`: `Revenue` của tháng cao nhất.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Avg Monthly Revenue`, `Best Month Revenue` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

