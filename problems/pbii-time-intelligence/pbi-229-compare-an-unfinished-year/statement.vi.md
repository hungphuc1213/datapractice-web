# Nửa năm so với cả năm

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Báo cáo 2026 cho thấy kênh nào cũng sụt mạnh. Nhưng dữ liệu dừng ở tháng 6/2026, còn báo cáo lại so sáu tháng với mười hai tháng. Có thể có kênh đang giảm thật, chỉ là lúc này không ai biết đó là kênh nào.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue LY to Date`: `Revenue` của năm 2025, nhưng chỉ tính đến đúng ngày tương ứng với đơn cuối cùng trong dữ liệu (không phân biệt kênh hay trạng thái).
- `YoY %`: mức thay đổi của `Revenue` so với `Revenue LY to Date`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue LY to Date`, `YoY %` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

