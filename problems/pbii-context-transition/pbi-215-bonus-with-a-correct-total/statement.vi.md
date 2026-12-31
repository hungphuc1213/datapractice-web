# Tiền thưởng có dòng Total đúng

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Mỗi quản lý ngành hàng được thưởng 2% phần doanh thu năm 2025 **vượt quá** 100.000.000. Từng dòng của báo cáo đều đúng, nhưng dòng Total lại cao hơn hẳn tổng của năm khoản thưởng, nên bộ phận tính lương trả lại.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Bonus`: với mỗi ngành hàng, 2% phần `Revenue` vượt 100.000.000, không vượt thì bằng 0. Dòng Total phải bằng tổng các dòng.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Bonus` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

