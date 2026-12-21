# Nhãn gửi thư với CONCAT_WS

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu. Đội sự kiện in một bảng tên cho mỗi lead.

## Dữ liệu

**`leads`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `lead_id` | INTEGER | mã lead |
| `full_name` | TEXT | họ tên như người dùng gõ (chưa làm sạch khoảng trắng, hoa thường) |
| `email` | TEXT | email như người dùng gõ; NULL hoặc trống khi không điền |
| `phone` | TEXT | số điện thoại như người dùng gõ; NULL khi không điền |
| `source` | TEXT | nguồn của lead; NULL khi không rõ |
| `city` | TEXT | thành phố như người dùng gõ; NULL khi không điền |
| `budget` | TEXT | ngân sách/tháng gõ vào ô chữ, ví dụ '1,500,000', ' 800000 ', trống hoặc NULL |
| `created_on` | DATE | ngày tạo lead |

## Yêu cầu

- `badge`: tên đã làm sạch, rồi ` - `, rồi thành phố đã làm sạch, ví dụ `Nguyen An - Ha Noi`. Làm sạch = bỏ khoảng trắng hai đầu và viết hoa chữ đầu mỗi từ (`INITCAP(TRIM(...))`); khoảng trắng thừa **giữa** các từ được giữ nguyên và vẫn tính vào độ dài.
- Khi city là NULL, badge chỉ có tên (không có ` - ` ở cuối).
- `name_length`: số ký tự của tên đã làm sạch.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | mã lead |
| 2 | `badge` | tên - thành phố |
| 3 | `name_length` | số ký tự của tên sạch |

**Sắp xếp:** Theo `lead_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (15/15 dòng)

| lead_id | badge | name_length |
|---|---|---|
| 1 | Vo Quan - Da Nang | 7 |
| 2 | Nguyen Minh - Can Tho | 11 |
| 3 | Tran Quan - Ho Chi Minh | 9 |
| 4 | Nguyen An - Ho Chi Minh | 9 |
| 5 | Vo  Nam - Hai Phong | 7 |
| 6 | Le Dung - Can Tho | 7 |
| 7 | Pham Phuong | 11 |
| 8 | Tran An - Ha Noi | 7 |
| 9 | Pham Khanh - Hai Phong | 10 |
| 10 | Nguyen Minh - Can Tho | 11 |
| 11 | Nguyen An - Ho Chi Minh | 9 |
| 12 | Nguyen Quan - Da Nang | 11 |
| 13 | Bui Giang - Hai Phong | 9 |
| 14 | Dang Quan - Hai Phong | 9 |
| 15 | Vo Chi - Can Tho | 6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
