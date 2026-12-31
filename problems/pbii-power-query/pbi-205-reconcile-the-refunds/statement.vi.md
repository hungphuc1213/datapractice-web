# Đối soát tiền hoàn với đơn hàng

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **khó** · Dạng bài: **Power Query**

## Bối cảnh

Ngân hàng tách khoản hoàn lớn thành hai lần chi, nên một đơn có thể xuất hiện hai lần trong `refunds`. Kiểm toán cần mỗi đơn được hoàn đúng một dòng: đã bán bao nhiêu, đã trả lại bao nhiêu, và chiếm tỷ lệ nào.

## Yêu cầu

- Bắt đầu từ `refunds`, **Group By** `order_id`: `payments` (Count Rows) và `refunded` (Sum của `refund_amount`).
- **Merge** với `fact_orders` theo `order_id` (Left Outer), expand cột `sales_amount`.
- **Custom Column** `refund_rate` = `[refunded] / [sales_amount]`.
- Giữ `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `refunds`, `fact_orders` (xem tab *Data*).

