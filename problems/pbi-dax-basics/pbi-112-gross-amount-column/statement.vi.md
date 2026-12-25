# Đo gross sales trước chiết khấu

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Sales muốn biết khuyến mãi thực sự tốn bao nhiêu. Bước đầu tiên là gross sales: giá trị từng đơn theo đơn giá, trước mọi chiết khấu.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-112.webp)

## Yêu cầu

- Calculated column `fact_orders[gross_amount]`: số lượng nhân đơn giá của từng đơn.
- `Gross Amount`: tổng của cột vừa tạo.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[year]` |
| Giá trị (measure cần định nghĩa) | `Gross Amount` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

