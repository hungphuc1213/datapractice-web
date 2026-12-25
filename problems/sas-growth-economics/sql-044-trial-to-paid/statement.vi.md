# Từ dùng thử đến trả tiền

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Hiệu quả tăng trưởng và định giá** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Ai cũng được dùng thử Nodara 14 ngày. Marketing nói tỷ lệ chuyển đổi cuối tháng 6 lao dốc. Hãy kiểm tra xem có phải các lượt dùng thử mới nhất chỉ là chưa kết thúc.

## Dữ liệu

**`trials`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `trial_id` | INTEGER | lượt dùng thử |
| `source` | TEXT | nguồn |
| `started_on` | DATE | ngày bắt đầu |
| `converted_on` | DATE | ngày trả tiền đầu tiên, NULL khi chưa trả |

## Yêu cầu

- Tính đến 2026-06-30. Chỉ xét lượt dùng thử đã kết thúc: `started_on` + 14 ngày không muộn hơn ngày đó.
- `conversion_pct` = số lượt trả tiền / số lượt đã kết thúc × 100, 1 chữ số.
- `avg_days_to_convert` = số ngày trung bình từ lúc bắt đầu đến lúc trả tiền trong các lượt đã trả, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `source` | nguồn |
| 2 | `finished_trials` | số lượt đã kết thúc |
| 3 | `converted` | số lượt chuyển thành trả tiền |
| 4 | `conversion_pct` | trial-to-paid rate |
| 5 | `avg_days_to_convert` | số ngày trung bình đến khi trả tiền |

**Sắp xếp:** Theo `conversion_pct` giảm dần, rồi `source`.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| source | finished_trials | converted | conversion_pct | avg_days_to_convert |
|---|---|---|---|---|
| Partner | 12 | 8 | 66.7 | 5 |
| Webinar | 10 | 4 | 40 | 4.3 |
| Ads | 26 | 6 | 23.1 | 8.8 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
