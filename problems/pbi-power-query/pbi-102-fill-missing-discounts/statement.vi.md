# Điền giá trị discount bị trống

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Trong `orders_raw`, một số đơn có `discount_pct` để trống: hệ thống không ghi nhận giảm giá, tức là 0%.

## Yêu cầu

- Bắt đầu từ `orders_raw`.
- Thay các giá trị trống (`null`) của `discount_pct` bằng `0` (**Replace Values**, giá trị cần tìm: `null`).
- Giữ `order_id`, `discount_pct`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `discount_pct` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

