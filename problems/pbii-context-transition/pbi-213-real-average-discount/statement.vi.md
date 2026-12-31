# Thực ra đang giảm giá bao nhiêu?

> Khóa: **Intermediate Power BI** · Chủ đề: **Iterator và context transition** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Giảm 20% cho một củ sạc và giảm 20% cho một màn hình tốn số tiền rất khác nhau. Trung bình cộng của `discount_pct` xem hai đơn này như nhau, nên phòng tài chính muốn tính mức giảm có trọng số theo số tiền.

## Yêu cầu

- Bài này tính mọi đơn, bất kể trạng thái.
- `Simple Avg Discount %`: trung bình của `discount_pct`, chia 100.
- `Weighted Discount %`: tiền giảm / tiền trước khi giảm. Với một đơn, tiền trước khi giảm là `quantity × unit_price`, tiền giảm bằng số đó × `discount_pct` / 100.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Simple Avg Discount %`, `Weighted Discount %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

