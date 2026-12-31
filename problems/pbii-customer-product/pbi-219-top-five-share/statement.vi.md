# Năm sản phẩm đầu bảng mang về bao nhiêu?

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Nếu cả một vùng chỉ sống nhờ năm sản phẩm thì hết hàng một món là thấy ngay. Ban quản lý muốn biết ở mỗi vùng, năm sản phẩm bán tốt nhất **của chính vùng đó** chiếm bao nhiêu doanh thu.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Top 5 Revenue`: `Revenue` của năm sản phẩm có `Revenue` cao nhất trong vùng của dòng.
- `Top 5 Share %`: `Top 5 Revenue` chia `Revenue`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Top 5 Revenue`, `Top 5 Share %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

