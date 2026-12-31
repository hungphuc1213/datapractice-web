# Tăng trưởng so với tháng trước

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Cuộc họp hằng tuần xem tăng trưởng so với tháng liền trước. Biểu đồ hiện tại có hai vấn đề: đường biểu diễn nằm ngang ở 0%, và tháng 7, tháng chưa có đơn nào, lại hiện −100%.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue PM`: `Revenue` của tháng liền trước.
- `MoM %`: mức thay đổi so với tháng trước, dạng số thập phân. **Để trống** khi chính tháng đó chưa có doanh thu.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue PM`, `MoM %` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

