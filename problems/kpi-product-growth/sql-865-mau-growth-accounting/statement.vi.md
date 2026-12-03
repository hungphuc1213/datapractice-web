# MAU = mới + giữ chân + quay lại

> Khóa: **KPI Metrics** · Chủ đề: **Product & growth metrics** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`monthly_active`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `month` | DATE | ngày đầu của tháng người dùng có hoạt động |

## Yêu cầu

- Với mọi tháng trừ tháng đầu tiên của dữ liệu: `mau` = số người hoạt động.
- `new_users` = hoạt động lần đầu tiên; `retained` = cũng hoạt động ở tháng trước; `resurrected` = từng hoạt động, nhưng không hoạt động ở tháng trước.
- `churned` = hoạt động ở tháng trước nhưng không hoạt động tháng này.
- Kiểm tra: mau = new_users + retained + resurrected.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | tháng |
| 2 | `mau` | người dùng hoạt động |
| 3 | `new_users` | người dùng mới |
| 4 | `retained` | giữ chân từ tháng trước |
| 5 | `resurrected` | quay lại sau thời gian vắng |
| 6 | `churned` | hoạt động tháng trước, tháng này thì không |

**Sắp xếp:** Theo `month` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| month | mau | new_users | retained | resurrected | churned |
|---|---|---|---|---|---|
| 2026-02-01 | 6 | 3 | 3 | 0 | 4 |
| 2026-03-01 | 13 | 5 | 5 | 3 | 1 |
| 2026-04-01 | 13 | 5 | 8 | 0 | 5 |
| 2026-05-01 | 10 | 0 | 5 | 5 | 8 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
