# Tỉ lệ chuyển đổi từng bước và toàn phễu

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event_time` | TIMESTAMP | thời điểm sự kiện |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase' |

## Yêu cầu

- Số người dùng khác nhau theo từng bước như bài đếm phễu (mọi bước đều hiện, 0 nếu không có ai).
- `step_rate`: users / users của bước **ngay trước** × 100, làm tròn 1 chữ số; NULL ở bước 1 (và khi bước trước có 0 người).
- `overall_rate`: users / users của bước 1 (`visit`) × 100, làm tròn 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step_no` | 1-5 |
| 2 | `step` | sự kiện |
| 3 | `users` | số người |
| 4 | `step_rate` | % so với bước trước, 1 chữ số |
| 5 | `overall_rate` | % so với lượt visit, 1 chữ số |

**Sắp xếp:** Theo `step_no` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| step_no | step | users | step_rate | overall_rate |
|---|---|---|---|---|
| 1 | visit | 9 | NULL | 100 |
| 2 | view_product | 6 | 66.7 | 66.7 |
| 3 | add_to_cart | 5 | 83.3 | 55.6 |
| 4 | checkout | 2 | 40 | 22.2 |
| 5 | purchase | 2 | 100 | 22.2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
