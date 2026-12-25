# Mở rộng date dimension

> Khóa: **Power BI Fundamentals** · Chủ đề: **Dimensional Modeling** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Finance chốt sổ theo năm và quý, nhưng phiên bản `dim_date` này chỉ có cột `date` (mỗi ngày của 2024-2025 một dòng, đã mark as date table).

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-111.webp)

## Yêu cầu

- Calculated column `dim_date[year]`: năm của `date`, dạng số.
- Calculated column `dim_date[quarter]`: text từ `Q1` đến `Q4`.
- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]`, `dim_date[quarter]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

Ở bài này `dim_date` chỉ có cột `date`.

