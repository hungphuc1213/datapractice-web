# Tách họ và tên khách hàng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Công cụ gửi email chào khách bằng tên, nên cần tách họ ra khỏi phần còn lại của họ tên.

## Yêu cầu

- Làm sạch `full_name` (**Trim**, **Capitalize Each Word**).
- **Split Column** `full_name` theo dấu cách **tại dấu cách bên trái nhất** ("Nguyen Minh Anh" → "Nguyen" + "Minh Anh").
- Đổi tên `full_name.1` → `family_name` và `full_name.2` → `other_names`.
- Giữ `customer_id`, `family_name`, `other_names`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `family_name`, `other_names` (thứ tự dòng không quan trọng). Bảng nguồn: `customers_raw` (xem tab *Data*).

