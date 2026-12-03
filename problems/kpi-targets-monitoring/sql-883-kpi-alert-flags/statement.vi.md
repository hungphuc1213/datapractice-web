# Gắn cờ cảnh báo khi KPI lệch ngưỡng

> Khóa: **KPI Metrics** · Chủ đề: **Đặt target & theo dõi KPI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipPay, một ví điện tử giả lập. Đội thanh toán báo cáo tỷ lệ thành công của từng merchant tích hợp mỗi ngày.

## Dữ liệu

**`daily_kpi`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | DATE | ngày |
| `metric` | TEXT | tên KPI |
| `value` | NUMERIC | giá trị KPI trong ngày |

## Yêu cầu

- Với mỗi KPI và ngày, `baseline` = trung bình **7 ngày trước đó** của cùng KPI (không tính ngày hiện tại), 2 chữ số.
- Chỉ các ngày có đủ 7 ngày dữ liệu trước đó.
- `deviation_pct` = (value - baseline) / baseline × 100, 2 chữ số (từ baseline chưa làm tròn).
- `status` = 'ALERT' khi |deviation_pct| > 20, ngược lại 'OK'.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `metric` | KPI |
| 2 | `day` | ngày |
| 3 | `value` | giá trị |
| 4 | `baseline` | trung bình 7 ngày trước |
| 5 | `deviation_pct` | % lệch so với baseline |
| 6 | `status` | 'ALERT' hoặc 'OK' |

**Sắp xếp:** Theo `metric` A→Z, rồi `day`.

## Kết quả mẫu trên dữ liệu ví dụ (15/15 dòng)

| metric | day | value | baseline | deviation_pct | status |
|---|---|---|---|---|---|
| orders | 2026-06-08 | 840 | 1190.71 | -29.45 | ALERT |
| orders | 2026-06-09 | 840 | 1143.2 | -26.52 | ALERT |
| orders | 2026-06-10 | 1152.4 | 1094.8 | 5.26 | OK |
| orders | 2026-06-11 | 720 | 1086.5 | -33.73 | ALERT |
| orders | 2026-06-12 | 1118.4 | 1028.36 | 8.76 | OK |
| orders | 2026-06-13 | 1108.6 | 1019.37 | 8.75 | OK |
| orders | 2026-06-14 | 1129.7 | 1010.49 | 11.8 | OK |
| orders | 2026-06-15 | 1241.4 | 987.01 | 25.77 | ALERT |
| success_rate | 2026-06-08 | 100.2 | 96.29 | 4.07 | OK |
| success_rate | 2026-06-09 | 58.2 | 96.96 | -39.97 | ALERT |
| success_rate | 2026-06-10 | 99.1 | 92.23 | 7.45 | OK |
| success_rate | 2026-06-11 | 94.7 | 91.99 | 2.95 | OK |
| success_rate | 2026-06-12 | 90.1 | 92 | -2.07 | OK |
| success_rate | 2026-06-13 | 58.2 | 91.09 | -36.1 | ALERT |
| success_rate | 2026-06-14 | 99.3 | 85.16 | 16.61 | OK |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
