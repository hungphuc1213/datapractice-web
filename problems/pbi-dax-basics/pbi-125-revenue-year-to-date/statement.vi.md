# Doanh thu lũy kế từ đầu năm (YTD)

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX cơ bản** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Mỗi cuối tháng, ban giám đốc xem doanh thu hoàn tất lũy kế từ ngày 1/1.

## Yêu cầu

- Định nghĩa `Total Revenue`, `Revenue`.
- Định nghĩa `Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )`.
- Visual: năm và tháng, với `Revenue` và `Revenue YTD`.

## Visual được chấm

| | |
|---|---|
| Hàng (Rows) | `dim_date[year]`, `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue YTD` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

