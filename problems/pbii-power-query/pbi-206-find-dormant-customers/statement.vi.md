# Khách chưa mua lần nào trong năm nay

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Nửa năm 2026 đã trôi qua. Đội marketing muốn gọi lại những khách cá nhân chưa đặt đơn nào trong năm nay. Đơn hủy vẫn được xem là có liên hệ, nên bài này không cần xét trạng thái đơn.

## Yêu cầu

- Bắt đầu từ `dim_customer`, giữ segment `Consumer`.
- Chỉ giữ khách **không có** dòng nào trong `orders_2026_raw` (**Merge Queries**, Left Anti, theo `customer_id`).
- Giữ `customer_id`, `full_name`, `city`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `full_name`, `city`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `dim_customer`, `orders_2026_raw` (xem tab *Data*).

