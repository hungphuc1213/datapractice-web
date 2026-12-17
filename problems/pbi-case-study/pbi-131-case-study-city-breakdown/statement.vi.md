# Case study 3: doanh thu theo thành phố

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chia sẻ & Case study** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Phần dưới của trang phân rã Revenue năm 2025 theo thành phố, kèm tỷ trọng của từng thành phố.

## Yêu cầu

- Định nghĩa `Revenue` (Completed).
- Định nghĩa `City % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_customer[city]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `City %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

