# Storyboard cho phễu mua vé

> Khóa: **Data Storytelling** · Chủ đề: **Mạch kể & kỹ thuật** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại GoTicket, một app đặt vé xem phim giả lập. Bạn đang lên storyboard cho bộ slide về phễu mua vé và cần slide cho thấy người dùng rơi rụng ở đâu. Một sự kiện có thể được ghi nhiều lần cho cùng một người.

## Dữ liệu

**`funnel_events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `funnel_step` | TEXT | 'open_app', 'pick_movie', 'pick_seat' hoặc 'pay' |
| `event_date` | DATE | ngày phát sinh sự kiện |

## Yêu cầu

- Thứ tự phễu: open_app → pick_movie → pick_seat → pay. Theo bước: `users` = số người dùng **khác nhau** đã tới bước đó.
- `step_conversion` = users của bước / users của bước **liền trước** × 100 (2 chữ số; NULL ở bước đầu).
- `lost_users` = users bước liền trước − users của bước (NULL ở bước đầu).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `funnel_step` | bước trong phễu |
| 2 | `users` | số người dùng khác nhau |
| 3 | `step_conversion` | % so với bước trước |
| 4 | `lost_users` | số người rơi rụng so với bước trước |

**Sắp xếp:** Theo thứ tự phễu (open_app trước).

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| funnel_step | users | step_conversion | lost_users |
|---|---|---|---|
| open_app | 45 | NULL | NULL |
| pick_movie | 34 | 75.56 | 11 |
| pick_seat | 22 | 64.71 | 12 |
| pay | 13 | 59.09 | 9 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
