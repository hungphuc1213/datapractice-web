# Làm mượt đường doanh thu

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Doanh thu theo tháng lên xuống thất thường, và cuộc họp nào cũng mở đầu bằng chuyện tháng trước cao hay thấp. Trung bình ba tháng cho thấy xu hướng thật. Những tháng chưa tới phải để trống.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue 3M Avg`: trung bình `Revenue` theo tháng của tháng này và hai tháng liền trước: đúng ba tháng **trọn vẹn**, kể cả khi vắt qua năm trước. **Để trống** khi tháng đó chưa có doanh thu.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue 3M Avg` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

