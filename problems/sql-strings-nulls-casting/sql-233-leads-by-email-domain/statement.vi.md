# Lead theo tên miền email

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu.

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

- `domain`: phần sau `@` của email, đã bỏ khoảng trắng và viết thường (`' AN5@GMAIL.COM'` → `gmail.com`).
- Bỏ các lead có email NULL hoặc rỗng (sau khi bỏ khoảng trắng).
- `leads`: số lead theo từng domain.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `domain` | domain email viết thường |
| 2 | `leads` | số lead |

**Sắp xếp:** Theo `leads` giảm dần, rồi `domain` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| domain | leads |
|---|---|
| gmail.com | 4 |
| outlook.com | 2 |
| yahoo.com | 2 |
| lydemo.edu.vn | 1 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
