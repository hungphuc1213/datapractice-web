# Lọc đơn hủy cho chiến dịch win-back

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Customer Success chạy chiến dịch win-back cho khách có đơn bị hủy. Danh sách phải đầy đủ: `orders_raw` có dòng trùng, và `status` được gõ nhiều kiểu (`cancelled`, ` Cancelled`, `CANCELLED`...).

![Cột status khi chưa làm sạch: một trạng thái có nhiều cách viết.](/pbi/pq-status.webp)

## Yêu cầu

- Xóa các dòng trùng (trên mọi cột).
- Làm sạch `status` bằng **Trim** rồi **Capitalize Each Word**.
- Giữ các dòng có `status` bằng `Cancelled`.
- Giữ `order_id`, `customer_id`, `status`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `customer_id`, `status` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

