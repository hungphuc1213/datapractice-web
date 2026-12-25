# Khử trùng lặp dữ liệu đơn hàng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Số dòng không khớp khi đối chiếu: job xuất dữ liệu chạy hai lần vào vài ngày, nên `orders_raw` có các dòng giống hệt nhau ở mọi cột. Nếu không xử lý, doanh thu sẽ bị thổi phồng.

![Đơn bị xuất hai lần: cùng một dòng xuất hiện lại.](/pbi/pq-duplicates.webp)

## Yêu cầu

- Bắt đầu từ `orders_raw`.
- **Remove Duplicates** trên **tất cả các cột** (dòng giống hệt nhau ở mọi cột).
- Giữ `order_id`, `status`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `status` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

