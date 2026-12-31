# Một biểu đồ, ba chỉ số

> Khóa: **Intermediate Power BI** · Chủ đề: **Báo cáo tương tác** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Trang báo cáo có ba biểu đồ gần như giống hệt nhau. Hãy thay bằng một biểu đồ: người xem chọn chỉ số từ `metric_list`, một bảng nhỏ không nối với model. Để chấm bài, tên chỉ số được đặt lên hàng thay vì nằm trong slicer.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Orders`: số đơn Completed. `Average Order Value`: `Revenue` / `Orders`.
- `Selected Metric`: giá trị của chỉ số trên dòng. Khi không có đúng một chỉ số được chọn, như ở dòng Total, hãy hiện `Revenue`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `metric_list[metric_name]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Selected Metric` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `metric_list`: không có quan hệ

