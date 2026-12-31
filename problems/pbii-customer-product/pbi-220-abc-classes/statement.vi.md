# Phân nhóm ABC cho kho hàng

> Khóa: **Intermediate Power BI** · Chủ đề: **Phân tích khách hàng và sản phẩm** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Kho chỉ đủ người để kiểm đếm một số sản phẩm mỗi tuần, phần còn lại mỗi quý một lần. Họ dùng cách phân nhóm ABC: xếp sản phẩm theo doanh thu, cộng dồn từ trên xuống, rồi cắt ở mốc 80% và 95%.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Cumulative %`: `Revenue` của sản phẩm này và mọi sản phẩm bán nhiều hơn nó, chia `Revenue` của toàn bộ sản phẩm.
- `Class`: `A` đến hết 0,80, `B` đến hết 0,95, trên mức đó là `C`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[product_name]` |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Cumulative %`, `Class` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

