# Số sản phẩm trung bình mỗi đơn

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Bộ phận logistics chọn kích thước hộp tiêu chuẩn dựa trên số sản phẩm trung bình mỗi đơn, theo category.

## Yêu cầu

- Định nghĩa `Avg Quantity = AVERAGE ( fact_orders[quantity] )`.
- Visual hiện measure theo `dim_product[category]`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Avg Quantity` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

