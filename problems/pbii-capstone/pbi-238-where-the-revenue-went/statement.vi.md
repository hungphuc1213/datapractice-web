# Phần 2: Doanh thu đã đi đâu?

> Khóa: **Intermediate Power BI** · Chủ đề: **Dự án cuối khóa: báo cáo ban giám đốc** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Doanh thu giảm 10,9% so với nửa đầu năm 2025. Ai cũng giải thích là "khách chi ít đi". Hãy kiểm tra điều đó: tách phần chênh lệch thành khách đã ngừng mua, khách mới có trong kỳ này, và khách mua ở cả hai kỳ.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**. So tháng 1–6/2026 với tháng 1–6/2025.
- `Change`: `Revenue` trừ doanh thu cùng kỳ 2025.
- `Lost`: doanh thu ở kỳ 2025 của những khách không có `Revenue` ở kỳ 2026, ghi là số **âm**.
- `Gained`: `Revenue` của những khách không có doanh thu ở kỳ 2025.
- `Kept`: phần chênh lệch đến từ khách có doanh thu ở cả hai kỳ. `Lost` + `Gained` + `Kept` = `Change`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Change`, `Lost`, `Gained`, `Kept` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

