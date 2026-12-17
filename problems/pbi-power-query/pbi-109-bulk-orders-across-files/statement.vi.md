# Đơn số lượng lớn trên cả hai file

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Kho chuẩn bị bao bì riêng cho đơn từ 5 sản phẩm trở lên và cần danh sách 2024-2025, đang nằm ở `orders_raw` (đến tháng 9/2025) và `orders_2025_q4`.

## Yêu cầu

- Bắt đầu từ `orders_raw` và **Append** `orders_2025_q4`.
- Xóa các dòng trùng.
- Giữ các đơn có `quantity` ≥ 5.
- Giữ `order_id`, `quantity`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `quantity` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw`, `orders_2025_q4` (xem tab *Data*).

