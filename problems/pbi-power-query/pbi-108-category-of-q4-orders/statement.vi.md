# Thêm category cho đơn hàng quý 4

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Bảng `orders_2025_q4` (tháng 10 đến tháng 12/2025) chỉ có `product_id`. Quản lý ngành hàng cần biết category của từng đơn.

## Yêu cầu

- Bắt đầu từ `orders_2025_q4`.
- **Merge Queries** với `products` theo `product_id` (**Left Outer**), chỉ expand cột `category` (không prefix).
- Giữ `order_id`, `category`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `category` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_2025_q4`, `products` (xem tab *Data*).

