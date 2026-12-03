# Retention D1 / D7 / D30 theo cohort

> Khóa: **KPI Metrics** · Chủ đề: **Product & growth metrics** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`signups`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `signup_date` | DATE | ngày đăng ký (ngày 0) |

**`activity`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `active_date` | DATE | ngày người dùng hoạt động (mỗi người mỗi ngày một dòng) |

## Yêu cầu

- Cohort = tháng đăng ký (`DATE_TRUNC('month', signup_date)::date`).
- `dN` = % người trong cohort hoạt động **đúng** ngày thứ N sau đăng ký (N = 1, 7, 30), 2 chữ số.
- Mọi cohort đều xuất hiện, kể cả khi không ai quay lại.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort_month` | tháng đăng ký |
| 2 | `users` | số người trong cohort |
| 3 | `d1` | % hoạt động ngày 1 |
| 4 | `d7` | % hoạt động ngày 7 |
| 5 | `d30` | % hoạt động ngày 30 |

**Sắp xếp:** Theo `cohort_month` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| cohort_month | users | d1 | d7 | d30 |
|---|---|---|---|---|
| 2026-01-01 | 12 | 100 | 41.67 | 8.33 |
| 2026-02-01 | 6 | 50 | 66.67 | 33.33 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
