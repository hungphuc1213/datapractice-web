# Tiêu đề tự viết theo số liệu

> Khóa: **Intermediate Power BI** · Chủ đề: **Báo cáo tương tác** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Các quản lý thường chỉ đọc tiêu đề rồi bỏ qua biểu đồ. Vậy tiêu đề nên nói luôn câu trả lời: "North: 97.3% of target". Có một vùng là *Unknown* có doanh thu nhưng không có chỉ tiêu, và không nên báo đỏ vùng này.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**. `Target`: chỉ tiêu của vùng trên dòng (`fact_target` không có quan hệ với vùng). `Achievement %`: `Revenue` / `Target`.
- `Status`: `On target` từ 100%, `Close` từ 95%, `Behind` nếu thấp hơn, `No target` khi không có chỉ tiêu.
- `Headline`: `<vùng>: <tỷ lệ đạt> of target`, lấy một chữ số thập phân (định dạng `0.0%`), hoặc `<vùng>: no target`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` |
| Giá trị (measure cần định nghĩa) | `Achievement %`, `Status`, `Headline` |
| Slicer / bộ lọc | `dim_date[year]` = 2025, `dim_date[quarter]` = Q3 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

