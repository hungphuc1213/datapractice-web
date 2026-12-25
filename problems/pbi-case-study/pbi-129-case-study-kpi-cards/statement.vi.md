# Capstone 1: Bộ KPI cho executive summary

> Khóa: **Power BI Fundamentals** · Chủ đề: **Triển khai, quản trị & Capstone** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

CEO cần một trang **Sales Overview 2025** để chuẩn bị ngân sách năm sau. Tầng trên cùng gồm bốn KPI card, tất cả tính trên đơn **Completed**. Page filter là năm = 2025.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-129.webp)

## Yêu cầu

- `Revenue`: `sales_amount` của đơn Completed.
- `Completed Orders`: số đơn Completed.
- `AOV (Completed)`: `Revenue` trên mỗi đơn hoàn tất.
- `Margin % (Completed)`: (`Revenue` − giá vốn của đơn Completed) / `Revenue`, dạng số thập phân (0.28 nghĩa là 28%).

## Visual được chấm

| Thành phần | Thiết lập |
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

