# Danh sách đơn bị hủy

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Bộ phận chăm sóc khách hàng gọi lại cho mọi khách có đơn bị hủy. `orders_raw` có đơn bị lặp, và `status` được gõ nhiều kiểu (`cancelled`, ` Cancelled`, `CANCELLED`...).

## Yêu cầu

- Xóa các dòng trùng (trên mọi cột).
- Làm sạch `status` bằng **Trim** rồi **Capitalize Each Word**.
- Giữ các dòng có `status` bằng `Cancelled`.
- Giữ `order_id`, `customer_id`, `status`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `customer_id`, `status` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

