# Tạo bảng hồ sơ khách hàng

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Đội CRM muốn mỗi khách hàng một dòng với bốn thông tin: số đơn, ngày mua đầu tiên, ngày mua gần nhất và số tiền đã chi. Đơn hủy và đơn trả không được tính.

## Yêu cầu

- Bắt đầu từ `fact_orders`, giữ các đơn `Completed`.
- **Group By** `customer_id` với bốn phép tính: `orders` (Count Rows), `first_order` (Min của `order_date`), `last_order` (Max của `order_date`), `revenue` (Sum của `sales_amount`).

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `orders`, `first_order`, `last_order`, `revenue`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `fact_orders` (xem tab *Data*).

