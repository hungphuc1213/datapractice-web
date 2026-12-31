# Phần 3: Hàng trong kho bán được bao lâu?

> Khóa: **Intermediate Power BI** · Chủ đề: **Dự án cuối khóa: báo cáo ban giám đốc** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Phòng mua hàng xin tiền nhập thêm hàng. Trước khi duyệt, ban giám đốc hỏi: với tốc độ bán hiện tại, hàng trong kho bán được bao lâu nữa? Cuối năm luôn bán chạy hơn mùa xuân, nên tốc độ bán phải tính trên trọn một năm.

## Yêu cầu

- `Closing Stock`: `stock_units` vào ngày cuối cùng có số đếm. `fact_stock` không có quan hệ với `dim_product`, nên bạn phải tự truyền ngành hàng sang.
- `Avg Monthly Units`: `quantity` của các đơn **Completed** trong 12 tháng tính đến ngày có đơn cuối cùng (tháng 7/2025 đến tháng 6/2026), chia 12.
- `Months of Cover`: `Closing Stock` / `Avg Monthly Units`.
- `Purchasing`: `Stop buying` khi trên 24 tháng, `Buy less` khi trên 12 tháng, còn lại là `Keep buying`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_product[category]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Closing Stock`, `Avg Monthly Units`, `Months of Cover`, `Purchasing` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_stock.count_date` → `dim_date.date`

