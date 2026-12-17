# Slicer: giữ một bộ lọc, bỏ một bộ lọc

> Khóa: **Power BI Fundamentals** · Chủ đề: **Trực quan hóa dữ liệu** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Quản lý cửa hàng Đà Nẵng dùng một trang có hai slicer: năm = 2025 và category = Fashion. Chị muốn xem doanh thu Fashion theo tháng và tỷ trọng của Fashion trong mọi category ở từng tháng.

## Yêu cầu

- Định nghĩa `Total Revenue` (mọi status): measure đi theo cả hai slicer.
- Định nghĩa `All Categories = CALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )`: bỏ qua slicer category nhưng giữ năm.
- Định nghĩa `Category Share = DIVIDE ( [Total Revenue], [All Categories] )`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue`, `All Categories`, `Category Share` |
| Slicer / bộ lọc | `dim_date[year]` = 2025, `dim_product[category]` = Fashion |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

