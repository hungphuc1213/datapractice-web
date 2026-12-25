# Phân tích gross margin theo category

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Finance so sánh khả năng sinh lời giữa các category. `cost_amount` là giá vốn của từng đơn.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-117.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Total Cost`: tổng `cost_amount`.
- `Margin %`: lãi gộp tính trên **doanh thu**, dạng số thập phân (0.28 nghĩa là 28%).

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Margin %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

