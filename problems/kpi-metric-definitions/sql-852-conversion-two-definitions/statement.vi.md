# Conversion rate: theo phiên và theo người dùng

> Khóa: **KPI Metrics** · Chủ đề: **Định nghĩa metric chuẩn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`app_sessions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `session_id` | INTEGER | phiên |
| `user_id` | TEXT | người dùng |
| `session_date` | DATE | ngày |
| `purchased` | BOOLEAN | có mua gói premium trong phiên này |

## Yêu cầu

- Theo ngày: `sessions`, `users` (không trùng), `session_cr` = số phiên có mua / số phiên × 100.
- `user_cr` = số người dùng có ít nhất một phiên mua trong ngày / số người dùng trong ngày × 100.
- Cả hai tỷ lệ làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_date` | ngày |
| 2 | `sessions` | số phiên |
| 3 | `users` | số người dùng |
| 4 | `session_cr` | conversion theo phiên (%) |
| 5 | `user_cr` | conversion theo người dùng (%) |

**Sắp xếp:** Theo `session_date` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| session_date | sessions | users | session_cr | user_cr |
|---|---|---|---|---|
| 2026-05-04 | 25 | 9 | 32 | 66.67 |
| 2026-05-05 | 18 | 8 | 22.22 | 50 |
| 2026-05-06 | 15 | 8 | 33.33 | 62.5 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
