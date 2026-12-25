# Tạo base measure doanh thu

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Ba team đang cộng `sales_amount` theo ba cách khác nhau. Model cần một base measure tường minh để mọi KPI về sau cùng tham chiếu.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-113.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

