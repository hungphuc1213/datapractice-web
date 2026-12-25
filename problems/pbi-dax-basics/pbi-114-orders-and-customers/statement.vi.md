# Đo order volume và active buyers

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

CEO muốn biết tăng trưởng đến từ nhiều người mua hơn hay mỗi người mua nhiều đơn hơn. Để trả lời cần hai base measure.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-114.webp)

## Yêu cầu

- `Total Orders`: số dòng của `fact_orders`.
- `Customers`: số khách hàng **khác nhau** có ít nhất một đơn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Total Orders`, `Customers` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

