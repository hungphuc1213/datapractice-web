# Gross amount: calculated column

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Team bán hàng muốn biết khuyến mãi tốn bao nhiêu: trước hết cần số tiền của mỗi đơn trước khi giảm giá.

## Yêu cầu

- Thêm calculated column `fact_orders[gross_amount] = fact_orders[quantity] * fact_orders[unit_price]`.
- Định nghĩa `Gross Amount = SUM ( fact_orders[gross_amount] )`; visual hiện measure theo năm.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Gross Amount` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

