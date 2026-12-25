# Hợp nhất đơn số lượng lớn từ hai extract

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Bộ phận fulfilment chuẩn bị bao bì riêng cho đơn từ 5 sản phẩm trở lên. Lịch sử 2024-2025 đang nằm ở hai extract: `orders_raw` (đến tháng 9/2025) và `orders_2025_q4`.

![Hai file đơn hàng sau khi Append.](/pbi/pq-append.webp)

## Yêu cầu

- Bắt đầu từ `orders_raw` và **Append** `orders_2025_q4`.
- Xóa các dòng trùng.
- Giữ các đơn có `quantity` ≥ 5.
- Giữ `order_id`, `quantity`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `quantity` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw`, `orders_2025_q4` (xem tab *Data*).

