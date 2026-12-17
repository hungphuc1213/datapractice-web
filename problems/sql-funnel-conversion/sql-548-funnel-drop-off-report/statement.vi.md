# Báo cáo rơi rụng của phễu

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **khó** · Dialect: **PostgreSQL**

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

- Với các bước 1-4 (visit … checkout): `users` = số người khác nhau có sự kiện đó, `reached_next` = số người trong đó cũng có bước **kế tiếp** (bất kỳ lúc nào), `dropped` = users − reached_next, `drop_rate` = dropped / users × 100, làm tròn 1 chữ số (NULL khi users = 0).
- `biggest_drop`: `'yes'` ở bước (hoặc các bước) có drop_rate cao nhất, còn lại `'no'`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step_no` | 1-4 |
| 2 | `step` | sự kiện |
| 3 | `users` | số người |
| 4 | `reached_next` | cũng đạt bước kế |
| 5 | `dropped` | users − reached_next |
| 6 | `drop_rate` | % rơi rụng, 1 chữ số |
| 7 | `biggest_drop` | 'yes' / 'no' |

**Sắp xếp:** Theo `step_no` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| step_no | step | users | reached_next | dropped | drop_rate | biggest_drop |
|---|---|---|---|---|---|---|
| 1 | visit | 11 | 9 | 2 | 18.2 | no |
| 2 | view_product | 9 | 7 | 2 | 22.2 | no |
| 3 | add_to_cart | 8 | 5 | 3 | 37.5 | no |
| 4 | checkout | 5 | 2 | 3 | 60 | yes |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
