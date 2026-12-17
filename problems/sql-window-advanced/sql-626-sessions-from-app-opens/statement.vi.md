# Tách phiên chơi từ lượt mở app

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại PlayNow, một studio game di động giả lập. App ghi lại mỗi lần người chơi mở game. Một **phiên** (session) gom các lượt mở app của cùng người chơi cách nhau **tối đa 30 phút**; khoảng cách hơn 30 phút thì bắt đầu phiên mới.

## Dữ liệu

**`app_opens`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `player_id` | INTEGER | mã người chơi |
| `opened_at` | TIMESTAMP | thời điểm mở game |

## Yêu cầu

- Khoảng cách đúng 30 phút vẫn cùng phiên; 31 phút thì sang phiên mới.
- Theo người chơi: `sessions` (số phiên), `opens` (số lượt mở app), `avg_opens_per_session` = opens / sessions, làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `player_id` | mã người chơi |
| 2 | `sessions` | số phiên |
| 3 | `opens` | số lượt mở |
| 4 | `avg_opens_per_session` | opens / sessions, 2 chữ số |

**Sắp xếp:** Theo `player_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| player_id | sessions | opens | avg_opens_per_session |
|---|---|---|---|
| 1 | 3 | 7 | 2.33 |
| 2 | 2 | 6 | 3 |
| 3 | 5 | 7 | 1.4 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
