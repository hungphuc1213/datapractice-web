# Tỉ lệ chuyển đổi theo kênh

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.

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

- Mỗi `channel` thu hút trong `users` một dòng, kể cả kênh không có người nào mua.
- `users`: số người của kênh; `buyers`: số người có ít nhất một sự kiện purchase; `conversion` = buyers / users × 100, làm tròn 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `users` | số người |
| 3 | `buyers` | số người đã mua |
| 4 | `conversion` | % người mua, 1 chữ số |

**Sắp xếp:** Theo `conversion` giảm dần, rồi `channel`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| channel | users | buyers | conversion |
|---|---|---|---|
| Social | 4 | 3 | 75 |
| Email | 5 | 1 | 20 |
| Referral | 1 | 0 | 0 |
| Search | 2 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
