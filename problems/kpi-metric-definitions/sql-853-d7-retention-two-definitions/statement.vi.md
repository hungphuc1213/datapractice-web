# Retention D7: đúng ngày và trong vòng 7 ngày

> Khóa: **KPI Metrics** · Chủ đề: **Định nghĩa metric chuẩn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`installs`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `install_date` | DATE | ngày cài đặt (ngày 0) |

**`activity`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `active_date` | DATE | ngày người dùng mở app (mỗi người mỗi ngày một dòng) |

## Yêu cầu

- Theo ngày cài: `installs` = số người cài trong ngày đó.
- `d7_exact` = % trong số đó hoạt động đúng ngày thứ 7 (`active_date = install_date + 7`).
- `d7_within` = % hoạt động ít nhất một ngày từ ngày 1 đến ngày 7 (không tính ngày 0).
- Tỷ lệ làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `install_date` | ngày cài |
| 2 | `installs` | số người cài |
| 3 | `d7_exact` | % hoạt động đúng ngày 7 |
| 4 | `d7_within` | % hoạt động trong ngày 1-7 |

**Sắp xếp:** Theo `install_date` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| install_date | installs | d7_exact | d7_within |
|---|---|---|---|
| 2026-02-02 | 6 | 66.67 | 100 |
| 2026-02-03 | 4 | 25 | 50 |
| 2026-02-04 | 4 | 25 | 25 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
