# Kiểm chứng filter propagation theo vùng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Dimensional Modeling** · Độ khó: **dễ** · Dạng bài: **DAX**

## Bối cảnh

Trước khi đưa model vào sử dụng, đội dữ liệu cần kiểm chứng bộ lọc từ dimension có đi tới fact hay không. Ca kiểm thử là doanh thu theo vùng: `region` nằm ở `dim_customer`, số tiền nằm ở `fact_orders`.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-110.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.
- Không cần thêm bộ lọc trong công thức: relationship sẽ đưa bộ lọc vùng sang bảng fact.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue` |
| Slicer / bộ lọc | không |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

