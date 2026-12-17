# Xóa đơn hàng bị trùng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Job xuất dữ liệu chạy hai lần vào vài ngày, nên `orders_raw` bị lặp một số đơn: các dòng giống hệt nhau ở mọi cột.

## Yêu cầu

- Bắt đầu từ `orders_raw`.
- **Remove Duplicates** trên **tất cả các cột** (dòng giống hệt nhau ở mọi cột).
- Giữ `order_id`, `status`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `status` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

