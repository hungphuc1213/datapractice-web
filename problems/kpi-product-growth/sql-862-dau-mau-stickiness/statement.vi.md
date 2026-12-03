# DAU, MAU và stickiness

> Khóa: **KPI Metrics** · Chủ đề: **Product & growth metrics** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "cùng một" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | TEXT | người dùng |
| `event_date` | DATE | ngày phát sinh sự kiện |
| `event_name` | TEXT | loại sự kiện (một người có thể có nhiều sự kiện trong ngày) |

## Yêu cầu

- Theo tháng (`DATE_TRUNC('month', event_date)::date`).
- `avg_dau` = trung bình trên các ngày **có sự kiện** của số người dùng không trùng mỗi ngày (2 chữ số).
- `mau` = số người dùng không trùng trong tháng.
- `stickiness` = avg_dau / mau × 100 (2 chữ số, từ avg_dau chưa làm tròn).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | ngày đầu tháng |
| 2 | `avg_dau` | số người dùng hoạt động trung bình mỗi ngày |
| 3 | `mau` | người dùng hoạt động trong tháng |
| 4 | `stickiness` | DAU / MAU (%) |

**Sắp xếp:** Theo `month` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| month | avg_dau | mau | stickiness |
|---|---|---|---|
| 2026-03-01 | 1.89 | 9 | 21.03 |
| 2026-04-01 | 2.22 | 11 | 20.2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
