# Activation rate theo kênh cài đặt

> Khóa: **KPI Metrics** · Chủ đề: **Product & growth metrics** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`installs`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `channel` | TEXT | kênh cài đặt |
| `install_date` | DATE | ngày cài |

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `event_name` | TEXT | sự kiện |
| `event_date` | DATE | ngày |

## Yêu cầu

- Người dùng được coi là **activated** khi có sự kiện `first_lesson_completed` trong vòng 3 ngày sau khi cài (từ ngày 0 đến ngày 3, tính cả hai đầu).
- Theo kênh: `installs`, `activated` (người dùng không trùng), `activation_rate` = activated / installs × 100 (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh cài đặt |
| 2 | `installs` | số người cài |
| 3 | `activated` | số người activated |
| 4 | `activation_rate` | % activated |

**Sắp xếp:** Theo `activation_rate` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| channel | installs | activated | activation_rate |
|---|---|---|---|
| Facebook Ads | 3 | 2 | 66.67 |
| TikTok Ads | 4 | 2 | 50 |
| Referral | 8 | 3 | 37.5 |
| Organic | 6 | 2 | 33.33 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
