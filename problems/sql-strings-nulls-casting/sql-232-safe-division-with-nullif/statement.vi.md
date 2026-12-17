# Chia an toàn với NULLIF

> Khóa: **SQL Fundamentals** · Chủ đề: **Chuỗi, NULL & ép kiểu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Kết quả từng chiến dịch quảng cáo nằm trong bảng `campaigns`. Form đăng ký từ quảng cáo và website đổ vào bảng `leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu.

## Dữ liệu

**`campaigns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `campaign` | TEXT | tên chiến dịch |
| `clicks` | INTEGER | số click quảng cáo (có thể bằng 0) |
| `signups` | INTEGER | số lead tạo ra (có thể bằng 0) |
| `spend` | INTEGER | chi phí quảng cáo (VND) |

## Yêu cầu

- `signup_rate` = signups / clicks × 100, làm tròn 2 chữ số; **NULL** khi clicks = 0 (không phải 0, không báo lỗi).
- `cost_per_signup` = spend / signups, làm tròn 0 chữ số; **NULL** khi signups = 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | tên chiến dịch |
| 2 | `signup_rate` | số lead trên 100 click, 2 chữ số |
| 3 | `cost_per_signup` | chi phí mỗi lead, 0 chữ số |

**Sắp xếp:** Theo `campaign` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (10/10 dòng)

| campaign | signup_rate | cost_per_signup |
|---|---|---|
| CMP-001 | NULL | NULL |
| CMP-002 | 0 | NULL |
| CMP-003 | 0 | NULL |
| CMP-004 | 0 | NULL |
| CMP-005 | 12.71 | 24528 |
| CMP-006 | 4.2 | 481579 |
| CMP-007 | NULL | NULL |
| CMP-008 | 16.24 | 246875 |
| CMP-009 | NULL | NULL |
| CMP-010 | 9.46 | 11842 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
