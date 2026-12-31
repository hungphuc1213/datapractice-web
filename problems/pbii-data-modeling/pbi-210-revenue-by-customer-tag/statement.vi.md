# Một khách hàng, nhiều nhãn

> Khóa: **Intermediate Power BI** · Chủ đề: **Data modeling nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Đội marketing gắn nhãn cho khách, và một khách có thể mang nhiều nhãn. `bridge_customer_tag` liệt kê các cặp. Với model hiện tại, đặt nhãn lên dòng không lọc được đơn hàng.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Tagged Revenue`: `Revenue` của những khách mang nhãn trên dòng đang xét.
- `Tag Share %`: `Tagged Revenue` chia doanh thu của toàn bộ khách.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_tag[tag_name]` |
| Giá trị (measure cần định nghĩa) | `Tagged Revenue`, `Tag Share %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `bridge_customer_tag.customer_id` → `dim_customer.customer_id`
- `bridge_customer_tag.tag_id` → `dim_tag.tag_id`

