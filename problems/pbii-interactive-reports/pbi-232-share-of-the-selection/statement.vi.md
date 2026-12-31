# Sửa công thức: tỷ trọng cộng lại không đủ 100%

> Khóa: **Intermediate Power BI** · Chủ đề: **Báo cáo tương tác** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Người xem chọn ba ngành hàng trên slicer và mong các tỷ trọng cộng lại thành 100%. Báo cáo vẫn chia cho cả năm ngành nên các dòng đang hiện cộng lại không đủ. Công thức đang dùng có sẵn trong khung code. Hãy sửa lại.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Share of Selection %`: `Revenue` của ngành chia `Revenue` của các ngành **đang được chọn trên slicer**. Dòng Total bằng 1.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Share of Selection %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025, `dim_product[category]` = Beauty, Electronics, Fashion |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

