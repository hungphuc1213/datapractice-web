# Đơn cũ phải tính theo giá vốn cũ

> Khóa: **Intermediate Power BI** · Chủ đề: **Data modeling nâng cao** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Nhà cung cấp đã tăng giá nhiều lần. `fact_orders[cost_amount]` được tính bằng giá vốn hiện tại, nên biên lợi nhuận của đơn cũ trông thấp hơn thực tế. `cost_history` lưu từng mức giá vốn cùng thời gian áp dụng: từ `valid_from` đến hết `valid_to`.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Margin % (Current Cost)`: (`Revenue` − `cost_amount` của đơn Completed) / `Revenue`.
- `Margin % (Cost at Order)`: cùng biên lợi nhuận đó, nhưng mỗi đơn dùng `quantity` × `unit_cost` có hiệu lực vào `order_date`. Một calculated column trên `fact_orders` là chỗ phù hợp để tra giá vốn này.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` |
| Giá trị (measure cần định nghĩa) | `Margin % (Current Cost)`, `Margin % (Cost at Order)` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `cost_history`: không có quan hệ

