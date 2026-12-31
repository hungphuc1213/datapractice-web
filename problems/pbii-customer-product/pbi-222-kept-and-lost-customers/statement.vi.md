# Khách ở lại và khách rời đi

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Doanh thu năm 2025 tăng nhẹ nên không ai hỏi gì về khách hàng. Giờ các quản lý vùng muốn biết trong số khách mua năm 2024, bao nhiêu người quay lại trong năm 2025 và bao nhiêu người không.

## Yêu cầu

- Chỉ tính đơn **Completed**.
- `Kept Customers`: khách có mua trong năm 2025 **và** cả năm 2024.
- `Lost Customers`: khách có mua năm 2024 nhưng **không** mua năm 2025.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Kept Customers`, `Lost Customers` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

