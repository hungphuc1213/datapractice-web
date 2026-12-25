# Phân khúc đơn hàng theo value tier

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Sales operations sẽ chuyển đơn giá trị cao cho một đội riêng. Các tier gồm `Large` từ 5.000.000 VND, `Medium` từ 1.000.000 VND, thấp hơn là `Small`.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-118.webp)

## Yêu cầu

- Calculated column `fact_orders[order_size]`: tier của từng đơn, dựa trên `sales_amount`. Người đọc sẽ dùng cột này trong slicer.
- `Total Orders`: số dòng của `fact_orders`.
- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `fact_orders[order_size]` |
| Giá trị (measure cần định nghĩa) | `Total Orders`, `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

