# Nên gọi cho nhóm khách nào trước?

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Tháng này tổng đài gọi được khoảng 150 khách. Danh sách đáng gọi nhất không phải người chi nhiều nhất mà là khách tốt đã lâu không quay lại. Hãy chia nhóm khách theo **số lần mua** và **lần mua gần nhất**, tính đến ngày 30/6/2026.

## Yêu cầu

- Tạo calculated column `dim_customer[customer_group]`. Chỉ tính đơn **Completed**.
- `No order`: chưa mua lần nào. `Loyal`: từ 5 đơn trở lên, đơn cuối cách ngày 30/6/2026 không quá 120 ngày. `At risk`: từ 5 đơn trở lên nhưng đơn cuối đã lâu hơn. `Occasional`: những khách còn lại.
- `Customers`: số khách.
- `Revenue`: `sales_amount` của các đơn **Completed**.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[customer_group]` |
| Giá trị (measure cần định nghĩa) | `Customers`, `Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

