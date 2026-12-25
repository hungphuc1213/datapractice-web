# Tạo extract giao nhận

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Đối tác giao nhận nhận một file extract mỗi ngày. Thỏa thuận chia sẻ dữ liệu chỉ cho phép năm trường, nên mọi cột khác của `orders_raw` phải ở lại UrbanCart.

![Bảng gốc trong Power Query Editor.](/pbi/pq-editor.webp)

## Yêu cầu

- Bắt đầu query từ `orders_raw` (**Source**).
- Chỉ giữ `order_id`, `order_date`, `customer_id`, `quantity`, `status` (**Choose Columns**).

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `order_date`, `customer_id`, `quantity`, `status` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

