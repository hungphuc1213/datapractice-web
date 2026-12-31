# Kiểm tra quyền xem trước khi publish

> Khóa: **Intermediate Power BI** · Chủ đề: **Hiệu năng và bảo mật** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Tuần sau báo cáo sẽ bật row-level security: mỗi quản lý chỉ xem được các vùng ghi cho họ trong `user_access`. Sai một dòng trong danh sách này là người này thấy số liệu của người kia. Hãy lập bảng đối chiếu để IT và phòng bán hàng cùng xác nhận.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**.
- `Visible Revenue`: `Revenue` của mọi vùng được ghi cho người trên dòng. Một người có thể phụ trách **nhiều** vùng.
- `Visible Share %`: `Visible Revenue` chia `Revenue` của toàn công ty.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `user_access[email]` |
| Giá trị (measure cần định nghĩa) | `Visible Revenue`, `Visible Share %` |
| Slicer / bộ lọc | `dim_date[year]` = 2025 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `user_access`: không có quan hệ

