# Case study 1: KPI card năm 2025

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chia sẻ & Case study** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

CEO của UrbanCart yêu cầu một trang **Sales Overview 2025**. Hàng trên cùng gồm bốn KPI card tính trên đơn **Completed**: Revenue, Completed Orders, AOV và Margin %. Page filter là năm = 2025.

## Yêu cầu

- `Revenue` và `Completed Orders` chỉ tính đơn Completed.
- `AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )`.
- `Margin % (Completed)` = (Revenue − giá vốn của đơn hoàn tất) / Revenue.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | không có (một dòng tổng) |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Completed Orders`, `AOV (Completed)`, `Margin % (Completed)` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

