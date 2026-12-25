# Bổ sung category cho đơn hàng Q4

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

`orders_2025_q4` (tháng 10 đến tháng 12/2025) chỉ có khóa `product_id`. Category manager muốn đọc mùa cao điểm theo ngành hàng mà không được mất đơn nào.

![Hộp thoại Merge giữa đơn quý 4 và products.](/pbi/pq-merge.webp)

## Yêu cầu

- Bắt đầu từ `orders_2025_q4`.
- **Merge Queries** với `products` theo `product_id` (**Left Outer**), chỉ expand cột `category` (không prefix).
- Giữ `order_id`, `category`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `category` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_2025_q4`, `products` (xem tab *Data*).

