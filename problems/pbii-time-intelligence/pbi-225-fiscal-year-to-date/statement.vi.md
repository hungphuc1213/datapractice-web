# Năm tài chính bắt đầu từ tháng 7

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Công ty mẹ của UrbanCart khóa sổ vào ngày 30/6. Bộ phận kiểm soát của họ không dùng được con số lũy kế quay về 0 vào tháng 1.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue FYTD`: `Revenue` lũy kế từ đầu năm tài chính, tính từ 1/7 đến 30/6.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue FYTD` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

