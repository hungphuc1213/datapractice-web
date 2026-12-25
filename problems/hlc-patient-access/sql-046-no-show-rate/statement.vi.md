# Những bệnh nhân không đến khám

> Khóa: **Healthcare Analytics** · Chủ đề: **Lịch hẹn và thời gian chờ** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bác sĩ chờ, bệnh nhân không đến, và cũng không ai khác được dùng khung giờ đó. Bệnh nhân hủy hẹn đúng hạn thì khác: khung giờ có thể dành cho người khác.

## Dữ liệu

**`appointments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `appointment_id` | INTEGER | lịch hẹn |
| `department` | TEXT | khoa |
| `appointment_date` | DATE | ngày trong tháng 6/2026 |
| `status` | TEXT | 'done', 'no_show' hoặc 'cancelled' (hủy đúng hạn) |
| `fee` | INTEGER | phí khám (nghìn VND) |

## Yêu cầu

- `expected_visits` = số lịch hẹn **không** bị hủy.
- `no_show_pct` = số lượt vắng / expected_visits × 100, 1 chữ số.
- `lost_fees` = tổng phí của các lượt vắng (0 khi không có).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | khoa |
| 2 | `expected_visits` | số lượt khám đã xếp chỗ |
| 3 | `no_shows` | số lượt vắng hẹn |
| 4 | `no_show_pct` | no-show rate |
| 5 | `lost_fees` | phí bị mất (nghìn VND) |

**Sắp xếp:** Theo `no_show_pct` giảm dần, rồi `department`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| department | expected_visits | no_shows | no_show_pct | lost_fees |
|---|---|---|---|---|
| Dermatology | 21 | 10 | 47.6 | 3570 |
| Pediatrics | 20 | 5 | 25 | 1580 |
| Cardiology | 22 | 4 | 18.2 | 1340 |
| Orthopedics | 25 | 3 | 12 | 1070 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
