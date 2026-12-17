# Đổi ngân sách từ chữ sang số

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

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

- Đổi `budget` sang số: bỏ khoảng trắng hai đầu và dấu phân cách hàng nghìn `,`, rồi CAST sang NUMERIC. Chuỗi trống (chỉ có khoảng trắng) nghĩa là **không rõ** (NULL), **không phải** 0.
- Theo `source` (source NULL → `'Unknown'`): `leads` = mọi lead, `with_budget` = số lead có ngân sách, `avg_budget` = trung bình các ngân sách đã biết, làm tròn 0 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `source` | nguồn hoặc 'Unknown' |
| 2 | `leads` | mọi lead |
| 3 | `with_budget` | lead có ngân sách |
| 4 | `avg_budget` | ngân sách trung bình, 0 chữ số |

**Sắp xếp:** Theo `source` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (7/7 dòng)

| source | leads | with_budget | avg_budget |
|---|---|---|---|
| Facebook Ads | 1 | 0 | NULL |
| Google Ads | 3 | 2 | 1100000 |
| Referral | 5 | 3 | 3266667 |
| TikTok Ads | 3 | 3 | 3066667 |
| Unknown | 3 | 3 | 2300000 |
| Website | 2 | 2 | 400000 |
| facebook ads | 2 | 2 | 2300000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
