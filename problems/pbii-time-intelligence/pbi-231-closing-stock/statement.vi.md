# Tồn kho không cộng theo thời gian

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

`fact_stock` lưu số đếm tồn kho của từng ngành hàng vào ngày làm việc cuối mỗi tháng. Một quý có ba lần đếm cùng một lô hàng. Báo cáo đã cộng cả ba nên cho ra lượng tồn gấp ba lần thực tế.

## Yêu cầu

- `Closing Stock`: `stock_units` vào **ngày cuối cùng có số đếm** trong quý.
- Dòng Total hiện lần đếm gần nhất của năm. Số đếm dừng ở tháng 6/2026.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[quarter]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Closing Stock` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_stock.count_date` → `dim_date.date`

