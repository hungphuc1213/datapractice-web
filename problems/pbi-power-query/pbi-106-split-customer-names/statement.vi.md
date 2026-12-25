# Tách họ tên để cá nhân hóa email

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Nền tảng email cá nhân hóa lời chào từ hai trường riêng. `customers_raw` chỉ có một cột `full_name`, và cột này cần được làm sạch trước.

![Menu Split column trong Power Query Editor.](/pbi/pq-split-menu.webp)

## Yêu cầu

- Làm sạch `full_name` (**Trim**, **Capitalize Each Word**).
- **Split Column** `full_name` theo dấu cách **tại dấu cách bên trái nhất** ("Nguyen Minh Anh" → "Nguyen" + "Minh Anh").
- Đổi tên `full_name.1` → `family_name` và `full_name.2` → `other_names`.
- Giữ `customer_id`, `family_name`, `other_names`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `family_name`, `other_names` (thứ tự dòng không quan trọng). Bảng nguồn: `customers_raw` (xem tab *Data*).

