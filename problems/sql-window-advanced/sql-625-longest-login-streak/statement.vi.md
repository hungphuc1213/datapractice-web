# Chuỗi đăng nhập dài nhất

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại PlayNow, một studio game di động giả lập. App ghi lại mỗi lần người chơi mở game. Bảng `logins` đã giữ mỗi người chơi mỗi ngày một dòng. **Chuỗi** (streak) là các ngày lịch liên tiếp.

## Dữ liệu

**`logins`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `player_id` | INTEGER | mã người chơi |
| `login_day` | DATE | một ngày người chơi mở game (mỗi người, mỗi ngày một dòng) |

## Yêu cầu

- Theo người chơi: `longest_streak` = số ngày của chuỗi ngày liên tiếp dài nhất, và `streak_start` = ngày đầu của chuỗi đó (nếu hai chuỗi dài bằng nhau, lấy chuỗi sớm hơn).
- `active_days`: số ngày có đăng nhập.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `player_id` | mã người chơi |
| 2 | `active_days` | số ngày đăng nhập |
| 3 | `longest_streak` | số ngày của chuỗi dài nhất |
| 4 | `streak_start` | ngày đầu của chuỗi đó |

**Sắp xếp:** Theo `player_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| player_id | active_days | longest_streak | streak_start |
|---|---|---|---|
| 1 | 8 | 6 | 2026-03-10 |
| 2 | 6 | 3 | 2026-03-02 |
| 3 | 8 | 2 | 2026-03-12 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
