# Capstone 2: Xu hướng doanh thu và YoY

> Khóa: **Power BI Fundamentals** · Chủ đề: **Triển khai, quản trị & Capstone** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Tầng giữa trả lời câu hỏi tăng trưởng đến từ thời điểm nào: line chart doanh thu từng tháng của 2025 so với 2024, kèm tỷ lệ tăng trưởng trong tooltip.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-130.webp)

## Yêu cầu

- `Revenue`: `sales_amount` của đơn Completed.
- `Revenue LY`: `Revenue` của cùng tháng năm trước.
- `Revenue YoY %`: mức thay đổi so với năm trước, dạng số thập phân (0.09 nghĩa là 9%).

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue LY`, `Revenue YoY %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

