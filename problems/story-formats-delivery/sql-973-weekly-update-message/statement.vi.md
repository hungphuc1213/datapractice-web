# Số liệu cho tin cập nhật hằng tuần

> Khóa: **Data Storytelling** · Chủ đề: **Hình thức & trình bày** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZenPay, một ví điện tử giả lập. Mỗi thứ Hai bạn gửi một tin cập nhật KPI ba dòng vào kênh team: tuần này so với tuần trước, kèm mũi tên cho từng KPI. Hãy dựng số liệu cho tin nhắn đó.

## Dữ liệu

**`kpi_daily`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `report_date` | DATE | ngày |
| `kpi` | TEXT | 'payments', 'new_users' hoặc 'tpv_million' |
| `amount` | INTEGER | số liệu trong ngày của KPI |

## Yêu cầu

- `this_week` = 7 ngày cuối của dữ liệu (`report_date` gần nhất và 6 ngày trước đó); `last_week` = 7 ngày trước nữa.
- `change_pct` = (this_week − last_week) / last_week × 100 (2 chữ số).
- `trend` = 'up' khi mức thay đổi ≥ 5 %, 'down' khi ≤ −5 %, còn lại 'flat' (so sánh trên giá trị chưa làm tròn).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `kpi` | KPI |
| 2 | `this_week` | tổng 7 ngày gần nhất |
| 3 | `last_week` | tổng 7 ngày trước đó |
| 4 | `change_pct` | % thay đổi |
| 5 | `trend` | 'up', 'down' hoặc 'flat' |

**Sắp xếp:** Theo `kpi` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| kpi | this_week | last_week | change_pct | trend |
|---|---|---|---|---|
| new_users | 4557 | 4340 | 5 | up |
| payments | 67963 | 71540 | -5 | down |
| tpv_million | 25557 | 25340 | 0.86 | flat |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
