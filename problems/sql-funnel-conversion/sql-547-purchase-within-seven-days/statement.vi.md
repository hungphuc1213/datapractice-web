# Mua trong 7 ngày kể từ khi đăng ký

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. Đội growth theo dõi bao nhiêu tài khoản mới mua hàng trong **7 ngày đầu**.

## Dữ liệu

**`users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | mã người dùng |
| `signup_date` | DATE | ngày tạo tài khoản |
| `channel` | TEXT | kênh thu hút |

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event_time` | TIMESTAMP | thời điểm sự kiện |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase' |

## Yêu cầu

- Cohort = tuần của `signup_date`: `signup_week` = `DATE_TRUNC('week', signup_date)::date` (tuần bắt đầu từ Thứ Hai).
- Một người được tính là chuyển đổi nếu có sự kiện purchase với `event_time` **trước** `signup_date + 7 ngày` (đăng ký ngày 2026-02-02 → mọi thời điểm đến hết 2026-02-08 23:59:59).
- Theo cohort: `signups`, `converted`, `conversion_7d` = converted / signups × 100, làm tròn 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `signup_week` | Thứ Hai của tuần đăng ký |
| 2 | `signups` | số tài khoản mới |
| 3 | `converted` | số người mua trong 7 ngày |
| 4 | `conversion_7d` | % chuyển đổi, 1 chữ số |

**Sắp xếp:** Theo `signup_week` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| signup_week | signups | converted | conversion_7d |
|---|---|---|---|
| 2026-02-02 | 3 | 1 | 33.3 |
| 2026-02-09 | 3 | 0 | 0 |
| 2026-02-16 | 2 | 0 | 0 |
| 2026-02-23 | 2 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
