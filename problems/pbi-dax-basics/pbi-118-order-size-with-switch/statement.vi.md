# Phân loại đơn hàng bằng SWITCH

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Team bán hàng phân loại đơn theo giá trị: `Large` từ 5.000.000 VND, `Medium` từ 1.000.000 VND, dưới mức đó là `Small`.

## Yêu cầu

- Thêm calculated column `fact_orders[order_size]` bằng `SWITCH ( TRUE (), ... )` trên `sales_amount`.
- Định nghĩa `Total Orders` và `Total Revenue`: visual hiện hai measure theo `fact_orders[order_size]`.

## Visual được chấm

| | |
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

