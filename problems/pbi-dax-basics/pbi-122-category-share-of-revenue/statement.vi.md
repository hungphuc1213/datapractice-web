# Tính contribution theo category

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Hội đồng quản trị rà soát danh mục sản phẩm và muốn biết mỗi category đóng góp bao nhiêu vào doanh thu ghi nhận.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-122.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.
- `Revenue % of Total`: `Revenue` của dòng chia cho `Revenue` của **mọi sản phẩm**.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Revenue % of Total` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

