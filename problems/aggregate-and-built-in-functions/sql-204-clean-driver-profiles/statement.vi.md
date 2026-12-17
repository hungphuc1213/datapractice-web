# Làm sạch hồ sơ tài xế

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Tài xế tự điền hồ sơ trong ứng dụng nên bảng `drivers` khá lộn xộn. Trước khi in thẻ tài xế cho **Lumora**, đội vận hành cần tên, biển số và dòng xe đã làm sạch cùng một nhãn thẻ ngắn.

## Dữ liệu

**`drivers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `driver_id` | INTEGER | Mã tài xế (khóa chính) |
| `full_name` | TEXT | Họ tên như lúc đăng ký: chữ hoa thường lẫn lộn, thừa khoảng trắng (không bao giờ rỗng) |
| `plate_number` | TEXT | Biển số như đã nhập, ví dụ `' 51a-123.45 '`: có thể viết thường và có khoảng trắng hai đầu |
| `vehicle_model` | TEXT | Dòng xe như đã nhập: chữ hoa thường lẫn lộn, thừa khoảng trắng; có thể NULL hoặc rỗng |
| `home_city` | TEXT | Thành phố nơi ở (giá trị sạch) |
| `joined_date` | DATE | Ngày tài xế gia nhập ZipRide |
| `birth_year` | INTEGER | Năm sinh, có thể NULL |

## Yêu cầu

- Chỉ lấy tài xế có `home_city = 'Lumora'`.
- `full_name`: bỏ khoảng trắng đầu/cuối, gộp mọi chuỗi khoảng trắng bên trong thành một dấu cách, rồi viết hoa chữ cái đầu mỗi từ (`INITCAP`), ví dụ `'  mai   linh TRAN '` → `'Mai Linh Tran'`.
- `plate`: `plate_number` bỏ khoảng trắng hai đầu, viết HOA, xóa mọi dấu chấm `.`, ví dụ `' 51a-123.45 '` → `'51A-12345'`.
- `vehicle_model`: làm sạch giống hệt `full_name`. Nếu dòng xe là NULL hoặc rỗng (chỉ có khoảng trắng), trả về **NULL**.
- `name_length`: số ký tự của `full_name` đã làm sạch.
- `card_label`: biển số đã làm sạch, rồi `' - '`, rồi dòng xe đã làm sạch, ví dụ `'51A-12345 - Toyota Vios'`. Khi dòng xe đã làm sạch là NULL thì dùng `'Unknown'`, ví dụ `'51H-24680 - Unknown'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `driver_id` | Mã tài xế |
| 2 | `full_name` | Tên đã làm sạch |
| 3 | `plate` | Biển số đã làm sạch |
| 4 | `vehicle_model` | Dòng xe đã làm sạch hoặc NULL |
| 5 | `name_length` | Độ dài tên đã làm sạch |
| 6 | `card_label` | `<plate> - <model or Unknown>` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| driver_id | full_name | plate | vehicle_model | name_length | card_label |
|---|---|---|---|---|---|
| 101 | Mai Linh Tran | 51A-12345 | Toyota Vios | 13 | 51A-12345 - Toyota Vios |
| 102 | Oscar Bell | 51B-67890 | Honda Wave | 10 | 51B-67890 - Honda Wave |
| 103 | Priya Nandakumar | 29C-00412 | NULL | 16 | 29C-00412 - Unknown |
| 107 | Ana Sofia Delgado | 30G-88888 | Ford Transit | 17 | 30G-88888 - Ford Transit |
| 108 | Kofi Mensah | 51H-24680 | NULL | 11 | 51H-24680 - Unknown |
| 109 | Ruby Ok | 29K-13579 | Vinfast Vf5 | 7 | 29K-13579 - Vinfast Vf5 |

## Ghi chú

- `REGEXP_REPLACE(s, '\s+', ' ', 'g')` gộp các khoảng trắng lặp lại.
- `'a' || NULL` là NULL trong PostgreSQL; `CONCAT` coi NULL là chuỗi rỗng.
- `NULLIF(x, '')` biến chuỗi rỗng thành NULL.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
