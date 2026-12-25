# Đánh giá channel mix năm 2025

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Doanh số trên Marketplace phải trả hoa hồng. Để lập ngân sách, Finance cần channel mix năm 2025 tính trên doanh thu ghi nhận.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-124.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.
- `Channel %`: tỷ trọng `Revenue` của kênh trên mọi kênh, trong năm đang chọn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Channel %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

