# Kênh liên hệ với COALESCE

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu. Đội sales gọi hoặc email cho từng lead bằng kênh liên hệ tốt nhất đang có.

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

- `contact`: email (đã bỏ khoảng trắng hai đầu) nếu có; nếu không thì số điện thoại như trong bảng; nếu không có cả hai thì chữ `'no contact'`. Email trống (chỉ có khoảng trắng) được coi là **không có email**: `NULLIF(TRIM(email), '')` đổi nó thành NULL.
- `source`: nguồn lead, hoặc `'Unknown'` khi NULL.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | mã lead |
| 2 | `contact` | email, nếu không thì phone, nếu không thì 'no contact' |
| 3 | `source` | nguồn hoặc 'Unknown' |

**Sắp xếp:** Theo `lead_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (15/15 dòng)

| lead_id | contact | source |
|---|---|---|
| 1 | 0908886271  | Unknown |
| 2 | 0909 373 190  | TikTok Ads |
| 3 | no contact | Website |
| 4 | an38@outlook.com | Referral |
| 5 | nam34@yahoo.com | TikTok Ads |
| 6 | 0974 665 164  | Unknown |
| 7 | 0921879436 | Referral |
| 8 | 0980898122  | Google Ads |
| 9 | khanh40@gmail.com | Referral |
| 10 | minh94@outlook.com | Website |
| 11 | an10@lydemo.edu.vn | Google Ads |
| 12 | quan56@GMAIL.COM | Unknown |
| 13 | giang2@yahoo.com | TikTok Ads |
| 14 | quan91@GMAIL.COM | Referral |
| 15 | 09964676 | facebook ads |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
