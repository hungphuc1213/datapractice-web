# Đưa chỉ tiêu về từng vùng

> Khóa: **Intermediate Power BI** · Chủ đề: **Data modeling nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Các quản lý vùng muốn so sánh theo từng vùng. `fact_target` có cột `region`, nhưng `dim_customer[region]` lặp lại ở nhiều khách nên không thể tạo quan hệ một-nhiều giữa hai bảng.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Target`: chỉ tiêu của vùng trên dòng đang xét. Truyền bộ lọc vùng bằng `TREATAS`.
- `Achievement %`: `Revenue` chia `Target`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Target`, `Achievement %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

