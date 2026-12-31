# Số đơn theo kênh và trạng thái

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Đội vận hành cần một bảng nhỏ để dán vào email: mỗi kênh một dòng, mỗi trạng thái đơn một cột, trong ô là số đơn. Cột `status` của file xuất vẫn còn lộn xộn.

## Yêu cầu

- Bắt đầu từ `orders_2026_raw`.
- Làm sạch `status` bằng **Trim** rồi **Capitalize Each Word**.
- Đếm số đơn theo `channel` và `status` (**Group By**).
- Chuyển các giá trị của `status` thành cột (**Pivot Column**).
- Giữ `channel`, `Completed`, `Cancelled`, `Returned`, đúng thứ tự này.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `channel`, `Completed`, `Cancelled`, `Returned`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `orders_2026_raw` (xem tab *Data*).

