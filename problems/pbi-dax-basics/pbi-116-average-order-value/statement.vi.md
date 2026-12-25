# Tính Average Order Value (AOV)

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Số đơn đang tăng, nhưng marketing nghi ngờ giá trị mỗi đơn lại giảm. Average order value sẽ trả lời câu hỏi này.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-116.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- `Total Orders`: số dòng của `fact_orders`.
- `AOV`: doanh thu trên mỗi đơn, xây từ hai measure trên bằng phép chia an toàn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `AOV` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

