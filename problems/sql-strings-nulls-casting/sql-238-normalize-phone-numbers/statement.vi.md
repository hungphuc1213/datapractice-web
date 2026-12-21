# Chuẩn hóa số điện thoại

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu. Trước khi đưa lead vào phần mềm tổng đài, số điện thoại phải theo một định dạng.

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

- Chỉ lấy lead có số điện thoại (`phone` khác NULL).
- `phone_clean`: chỉ giữ chữ số (`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')`); nếu kết quả bắt đầu bằng `84` thì thay `84` đó bằng `0` (`+84 912 345 678` → `0912345678`).
- `is_valid`: `'yes'` khi `phone_clean` có đúng 10 chữ số và bắt đầu bằng `0`, ngược lại `'no'`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | mã lead |
| 2 | `phone_clean` | chỉ chữ số, 84 → 0 |
| 3 | `is_valid` | 'yes' / 'no' |

**Sắp xếp:** Theo `lead_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (15/17 dòng)

| lead_id | phone_clean | is_valid |
|---|---|---|
| 1 | 0998359426 | yes |
| 2 | 0907142278 | yes |
| 3 | 0940177123 | yes |
| 4 | 0966970181 | yes |
| 5 | 0970986880 | yes |
| 6 | 0937035983 | yes |
| 8 | 0933625675 | yes |
| 9 | 0928722530 | yes |
| 11 | 0969289726 | yes |
| 12 | 0909951161 | yes |
| 13 | 0977144568 | yes |
| 14 | 0970669103 | yes |
| 15 | 0937276599 | yes |
| 16 | 0986282562 | yes |
| 17 | 09074856 | no |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
