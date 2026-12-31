# Khách mới có quay lại không?

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Cohort là nhóm khách bắt đầu mua trong cùng một quý. So các cohort với nhau sẽ thấy khách mới gần đây có tốt bằng khách thời kỳ đầu không: bao nhiêu người đặt đơn thứ hai trong vòng 90 ngày?

## Yêu cầu

- Tạo `dim_customer[cohort]`: năm và quý của đơn **Completed** đầu tiên, viết theo dạng `2024-Q1`. Khách chưa có đơn nào nhận giá trị `No order`.
- `Cohort Size`: số khách.
- `Back in 90 Days %`: tỷ lệ khách trong cohort có thêm một đơn Completed vào một ngày **sau đó**, cách đơn đầu không quá 90 ngày.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[cohort]` |
| Giá trị (measure cần định nghĩa) | `Cohort Size`, `Back in 90 Days %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

