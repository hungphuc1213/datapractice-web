# Theo dõi cancellation rate

> Khóa: **Power BI Fundamentals** · Chủ đề: **DAX & Evaluation Context** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Vận hành theo dõi chất lượng đơn hàng theo kênh. Cancellation rate cao là dấu hiệu của vấn đề tồn kho hoặc thanh toán.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-121.webp)

## Yêu cầu

- `Total Orders`: số dòng của `fact_orders`.
- `Cancelled Orders`: số đơn có status là `Cancelled`.
- `Cancellation Rate`: đơn hủy trên **tất cả** đơn.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_channel[channel_name]` |
| Giá trị (measure cần định nghĩa) | `Cancellation Rate` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

