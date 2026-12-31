# Khách mới theo tháng

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Đội marketing chi tiền quảng cáo để có khách **mới**. Số người mua mỗi tháng không cho biết quảng cáo có hiệu quả không, vì trong đó có cả khách quen.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Buyers`: số khách khác nhau có đơn Completed trong tháng.
- `New Customers`: những khách mua trong tháng và **chưa có đơn Completed nào trước** tháng đó, kể cả ở các năm trước.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Buyers`, `New Customers` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

