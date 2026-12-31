# So Chủ nhật với Chủ nhật

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Các cửa hàng trưởng so doanh thu từng ngày với năm ngoái. Ngày 7/6/2026 là Chủ nhật, còn 7/6/2025 là thứ Bảy, nên phép so bị lệch một thứ trong tuần. Ngành bán lẻ thường lùi 364 ngày, tức đúng 52 tuần.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue 52W Ago`: `Revenue` của ngày cách đó đúng 364 ngày.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[date]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue 52W Ago` |
| Slicer / bộ lọc | `dim_date[year]` = 2026, `dim_date[month]` = 6 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

