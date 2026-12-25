# Capstone 3: Đóng góp doanh thu theo thành phố

> Khóa: **Power BI Fundamentals** · Chủ đề: **Triển khai, quản trị & Capstone** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Tầng dưới cho thấy doanh thu tập trung ở đâu, để CEO quyết định thị trường nào được ưu tiên ngân sách.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-131.webp)

## Yêu cầu

- `Revenue`: `sales_amount` của đơn Completed.
- `City %`: tỷ trọng `Revenue` của thành phố trên mọi thành phố, trong năm 2025.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[city]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `City %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

