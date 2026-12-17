# Thời gian đến lần mua đầu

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

- Với mỗi người đã mua: số giờ từ **lượt visit đầu tiên** đến **lần mua đầu tiên** (`EXTRACT(EPOCH FROM …) / 3600`).
- Theo `channel` thu hút (từ `users`): `buyers`, `median_hours` (`PERCENTILE_CONT(0.5)`), làm tròn 1 chữ số.
- Kênh không có người mua thì không hiện.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh thu hút |
| 2 | `buyers` | số người đã mua |
| 3 | `median_hours` | trung vị số giờ từ visit đầu đến lần mua đầu, 1 chữ số |

**Sắp xếp:** Theo `channel` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| channel | buyers | median_hours |
|---|---|---|
| Referral | 3 | 19.2 |
| Search | 2 | 22.5 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
