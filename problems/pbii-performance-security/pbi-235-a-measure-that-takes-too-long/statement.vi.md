# Sửa công thức: measure chạy quá lâu

> Khóa: **Intermediate Power BI** · Chủ đề: **Hiệu năng và bảo mật** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Bộ phận chống gian lận xem lại mọi đơn lớn hơn hai lần mức trung bình của chính khách đó. Measure có sẵn trong khung code cho ra số đúng, nhưng nó tính lại mức trung bình cho **từng đơn hàng**, và cũng không dùng làm slicer được. Hãy chuyển phần việc này vào các cột, chỉ tính một lần lúc refresh.

## Yêu cầu

- Tạo `dim_customer[average_order]`: `sales_amount` trung bình của các đơn Completed của khách, tính trên mọi năm.
- Tạo `fact_orders[order_size]`: `Large` khi `sales_amount` **lớn hơn 2 ×** mức trung bình của khách đó, còn lại là `Normal`.
- `Orders`: số đơn Completed.
- `Revenue`: `sales_amount` của các đơn **Completed**.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `fact_orders[order_size]` |
| Giá trị (measure cần định nghĩa) | `Orders`, `Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

