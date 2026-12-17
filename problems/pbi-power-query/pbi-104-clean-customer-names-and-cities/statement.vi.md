# Làm sạch tên và thành phố khách hàng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Team CRM sẽ import danh sách khách hàng, nhưng tên bị gõ lẫn hoa / thường, dư khoảng trắng, còn thành phố có nhiều cách viết.

| Cách viết | Thay bằng |
|---|---|
| `HCM` | `Ho Chi Minh City` |
| `TP HCM` | `Ho Chi Minh City` |
| `Ho Chi Minh` | `Ho Chi Minh City` |
| `Hanoi` | `Ha Noi` |
| `HN` | `Ha Noi` |
| `Danang` | `Da Nang` |

## Yêu cầu

- Bắt đầu từ `customers_raw`.
- `full_name`: **Trim**, rồi **Capitalize Each Word** ("  NGUYEN minh anh " → "Nguyen Minh Anh").
- `city`: thay mỗi cách viết ở bảng trên bằng tên chuẩn (bật **Match entire cell contents**), và city trống (`null`) bằng `Unknown`.
- Giữ `customer_id`, `full_name`, `city`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `full_name`, `city` (thứ tự dòng không quan trọng). Bảng nguồn: `customers_raw` (xem tab *Data*).

