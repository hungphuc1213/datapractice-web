# Chỉ tính các ngành hàng trọng tâm

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Electronics và Fashion là hai ngành hàng trọng tâm năm nay. Báo cáo cần một cột chỉ hiện doanh thu của hai ngành này và để trống ở các ngành còn lại. Lần thử đầu tiên cho ra cùng một con số ở cả năm dòng.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Focus Revenue`: `Revenue` của Electronics và Fashion, **vẫn giữ** ngành hàng của dòng. Dòng Total cộng cả hai.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Focus Revenue` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

