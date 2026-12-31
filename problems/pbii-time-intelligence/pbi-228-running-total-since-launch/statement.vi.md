# Sửa công thức: lũy kế bị quay về 0

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Các nhà sáng lập muốn thấy một đường đi lên từ đơn đầu tiên tháng 1/2024 đến hôm nay. Công thức có sẵn trong khung code chạy không báo lỗi, nhưng cứ đến tháng 1 là đường này lại rơi xuống. Hãy sửa lại.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue to Date`: toàn bộ `Revenue` từ ngày đầu tiên của dữ liệu đến hết quý của dòng. **Để trống** ở những quý chưa có doanh thu.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]`, `dim_date[quarter]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue to Date` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

