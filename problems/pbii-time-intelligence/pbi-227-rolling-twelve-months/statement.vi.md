# Doanh thu 12 tháng gần nhất

> Khóa: **Intermediate Power BI** · Chủ đề: **Time intelligence nâng cao** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Ngân hàng cho vay vốn nhập hàng chỉ nhìn một con số: doanh thu 12 tháng gần nhất. Con số này lúc nào cũng gồm trọn một năm, nên dịp lễ và các đợt khuyến mãi có trọng lượng như nhau ở mọi tháng của báo cáo.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Revenue 12M`: `Revenue` của 12 tháng **trọn vẹn**, kết thúc ở tháng này.
- `Revenue 12M Growth %`: mức thay đổi so với 12 tháng kết thúc trước đó đúng một năm.
- Cả hai **để trống** khi chính tháng đó chưa có doanh thu.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Revenue 12M`, `Revenue 12M Growth %` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

