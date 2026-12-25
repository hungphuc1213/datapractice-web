# Xử lý giá trị thiếu của discount

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Data profiling phát hiện một số đơn trong `orders_raw` bị trống `discount_pct`. Team khuyến mãi xác nhận quy tắc nghiệp vụ: không ghi nhận giá trị nghĩa là không có khuyến mãi, tức 0%.

![Các đơn đang bị trống discount_pct.](/pbi/pq-missing.webp)

## Yêu cầu

- Bắt đầu từ `orders_raw`.
- Thay các giá trị trống (`null`) của `discount_pct` bằng `0` (**Replace Values**, giá trị cần tìm: `null`).
- Giữ `order_id`, `discount_pct`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `order_id`, `discount_pct` (thứ tự dòng không quan trọng). Bảng nguồn: `orders_raw` (xem tab *Data*).

