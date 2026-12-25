# Thời gian chờ ở phòng cấp cứu

> Khóa: **Healthcare Analytics** · Chủ đề: **Lịch hẹn và thời gian chờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Thời gian chờ trung bình đạt mục tiêu mà phàn nàn vẫn nhiều. Hãy báo cáo trải nghiệm của một bệnh nhân điển hình và một bệnh nhân kém may mắn, theo từng mức triage.

## Dữ liệu

**`visits`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `visit_id` | INTEGER | lượt đến |
| `level` | TEXT | mức triage, 1 = khẩn cấp nhất |
| `arrived_at` | TIMESTAMP | thời điểm đến |
| `seen_at` | TIMESTAMP | thời điểm gặp bác sĩ, NULL khi bệnh nhân bỏ về trước đó |

**`targets`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `level` | TEXT | mức triage |
| `target_min` | INTEGER | thời gian chờ tối đa chấp nhận được (phút) |

## Yêu cầu

- Thời gian chờ = số phút từ lúc đến tới lúc gặp bác sĩ. `median_wait` và `p90_wait` dùng `PERCENTILE_CONT` trên những bệnh nhân đã gặp bác sĩ, 1 chữ số.
- `within_target_pct` = số bệnh nhân được khám trong mục tiêu / **mọi lượt đến** × 100, 1 chữ số. Người bỏ về thì không được khám đúng hạn.
- `left_without_being_seen` = số lượt đến không có `seen_at`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `level` | mức triage |
| 2 | `arrivals` | số lượt đến |
| 3 | `median_wait` | trung vị thời gian chờ (phút) |
| 4 | `p90_wait` | phân vị 90 (phút) |
| 5 | `within_target_pct` | tỷ lệ khám đúng mục tiêu |
| 6 | `left_without_being_seen` | số người bỏ về trước khi gặp bác sĩ |

**Sắp xếp:** Theo `level`.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| level | arrivals | median_wait | p90_wait | within_target_pct | left_without_being_seen |
|---|---|---|---|---|---|
| 1 Emergency | 25 | 6 | 8 | 96 | 0 |
| 2 Urgent | 21 | 27 | 43 | 61.9 | 0 |
| 3 Standard | 51 | 84.5 | 248.5 | 47.1 | 9 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
