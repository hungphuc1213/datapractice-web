# Chuẩn hóa master data khách hàng

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Dự án chuyển đổi CRM cần master data khách hàng đã chuẩn hóa. Tên đang lẫn chữ hoa, chữ thường và thừa khoảng trắng, còn một thành phố lại có nhiều cách viết.

| Cách viết | Thay bằng |
|---|---|
| `HCM` | `Ho Chi Minh City` |
| `TP HCM` | `Ho Chi Minh City` |
| `Ho Chi Minh` | `Ho Chi Minh City` |
| `Hanoi` | `Ha Noi` |
| `HN` | `Ha Noi` |
| `Danang` | `Da Nang` |

![Dữ liệu khách hàng gốc: viết hoa lộn xộn, thừa khoảng trắng, thiếu thành phố.](/pbi/pq-quality.webp)

## Yêu cầu

- Bắt đầu từ `customers_raw`.
- `full_name`: **Trim**, rồi **Capitalize Each Word** ("  NGUYEN minh anh " → "Nguyen Minh Anh").
- `city`: thay mỗi cách viết ở bảng trên bằng tên chuẩn (bật **Match entire cell contents**), và city trống (`null`) bằng `Unknown`.
- Giữ `customer_id`, `full_name`, `city`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `customer_id`, `full_name`, `city` (thứ tự dòng không quan trọng). Bảng nguồn: `customers_raw` (xem tab *Data*).

