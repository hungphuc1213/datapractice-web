# Tìm lead với ILIKE

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu. Một bạn sales cần mọi lead có tên chứa **nguyen** và đến từ quảng cáo **Facebook**.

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

- Giữ các lead có `full_name` chứa `nguyen` ở **mọi** kiểu hoa thường (`Nguyen`, `NGUYEN`, `nguyen`).
- và có `source` bắt đầu bằng `facebook` ở mọi kiểu hoa thường (`Facebook Ads`, `facebook ads`).
- `clean_name`: `full_name` đã bỏ khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ (`INITCAP(TRIM(...))`). Khoảng trắng thừa **giữa** các từ được giữ nguyên.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | mã lead |
| 2 | `clean_name` | tên đã trim và viết hoa chữ đầu |
| 3 | `source` | nguồn như trong bảng |

**Sắp xếp:** Theo `lead_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| lead_id | clean_name | source |
|---|---|---|
| 12 | Nguyen Vy | facebook ads |
| 19 | Nguyen Chi | Facebook Ads |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
