# Xếp hạng sản phẩm

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Tuần sau đội mua hàng gặp nhà cung cấp và cần bảng xếp hạng 60 sản phẩm theo doanh thu năm 2025. Ở bản nháp đầu tiên, sản phẩm nào cũng đứng hạng 1.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Product Rank`: thứ hạng của sản phẩm trong **toàn bộ** sản phẩm, `Revenue` cao nhất là hạng 1.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[product_name]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Product Rank` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

