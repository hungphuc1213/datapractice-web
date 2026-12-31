# Phần 1: Công ty có đạt chỉ tiêu không?

> Khóa: **Intermediate Power BI** · Chủ đề: **Dự án cuối khóa: báo cáo ban giám đốc** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Tháng 7/2026, thứ Sáu này ban giám đốc họp. Bảng đầu tiên của báo cáo phải trả lời một câu: nửa đầu năm kết quả ra sao? Bản nháp ghi công ty đạt 100,9% chỉ tiêu. Giám đốc tài chính không tin, vì trong đó có cả doanh thu của vùng *Unknown*, một vùng chưa từng được giao chỉ tiêu.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Target to Date`: chỉ tiêu của những tháng đã có đơn hàng (tháng 1 đến tháng 6). `fact_target` không có quan hệ với vùng.
- `Achievement %`: doanh thu / chỉ tiêu, chỉ tính doanh thu của những vùng **có chỉ tiêu**, kể cả ở dòng Total. Vùng không có chỉ tiêu thì để trống.
- `Growth %`: tăng trưởng so với đúng sáu tháng đó của năm 2025, tính mọi vùng.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Revenue`, `Target to Date`, `Achievement %`, `Growth %` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

