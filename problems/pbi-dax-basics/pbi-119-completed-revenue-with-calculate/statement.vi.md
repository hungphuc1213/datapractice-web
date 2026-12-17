# Doanh thu đơn hoàn tất với CALCULATE

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Đơn hủy và đơn trả hàng không mang lại tiền. Từ bài này, KPI chính của khóa là doanh thu của các đơn **Completed**.

## Yêu cầu

- Định nghĩa `Total Revenue`.
- Định nghĩa `Revenue = CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )`; visual hiện cả hai theo năm.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue`, `Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

