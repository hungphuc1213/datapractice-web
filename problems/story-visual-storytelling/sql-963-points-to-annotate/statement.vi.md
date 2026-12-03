# Chọn điểm cần chú thích

> Khóa: **Data Storytelling** · Chủ đề: **Visual storytelling** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FitNow, một app tập luyện giả lập. Bạn đang vẽ biểu đồ đường số đăng ký mỗi ngày cho team marketing và chỉ muốn chú thích ba điểm: đỉnh, đáy và ngày gần nhất.

## Dữ liệu

**`daily_signups`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `signup_date` | DATE | ngày |
| `signups` | INTEGER | số đăng ký mới trong ngày |

## Yêu cầu

- Trả về đúng ba dòng, `marker` = 'peak' (nhiều đăng ký nhất), 'trough' (ít nhất) và 'latest' (ngày cuối).
- Nếu đỉnh hoặc đáy bằng nhau, lấy ngày **sớm nhất**.
- `vs_avg_pct` = (signups − số đăng ký trung bình mỗi ngày) / trung bình × 100 (2 chữ số), trung bình tính trên mọi ngày.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `marker` | 'peak', 'trough' hoặc 'latest' |
| 2 | `signup_date` | ngày |
| 3 | `signups` | số đăng ký |
| 4 | `vs_avg_pct` | % cao hơn (+) hoặc thấp hơn (−) trung bình ngày |

**Sắp xếp:** Theo `signup_date` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| marker | signup_date | signups | vs_avg_pct |
|---|---|---|---|
| peak | 2026-10-05 | 227 | 44.84 |
| trough | 2026-10-18 | 80 | -48.96 |
| latest | 2026-10-22 | 177 | 12.94 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
