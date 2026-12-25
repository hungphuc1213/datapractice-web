# Báo cáo tăng trưởng year-over-year

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Báo cáo thường niên mở đầu bằng một con số: doanh thu ghi nhận tăng trưởng bao nhiêu?

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-127.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.
- `Revenue LY`: `Revenue` của cùng kỳ năm trước.
- `Revenue YoY %`: mức thay đổi so với năm trước, tính trên **năm trước**, dạng số thập phân (0.09 nghĩa là 9%).

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Revenue YoY %` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

