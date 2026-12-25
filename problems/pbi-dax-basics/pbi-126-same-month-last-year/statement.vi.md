# Tạo baseline cùng kỳ năm trước

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Doanh số của UrbanCart có tính mùa vụ nên so tháng 5 với tháng 4 không nói lên nhiều. Mỗi tháng của 2025 cần lấy cùng tháng năm 2024 làm baseline.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-126.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.
- `Revenue LY`: `Revenue` của cùng kỳ năm trước.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Revenue LY` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

