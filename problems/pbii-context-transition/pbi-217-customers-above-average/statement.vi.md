# Khách chi nhiều hơn mức trung bình

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Chương trình khách hàng thân thiết bắt đầu từ những khách chi nhiều hơn mức trung bình **của vùng mình**. Trước khi gửi thư mời, đội marketing cần biết có bao nhiêu người.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Avg Revenue per Customer`: `Revenue` trung bình của những khách có doanh thu trong năm 2025.
- `Customers above Avg`: số khách có `Revenue` cao hơn mức trung bình đó, xét trong vùng của dòng đang tính.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Avg Revenue per Customer`, `Customers above Avg` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

