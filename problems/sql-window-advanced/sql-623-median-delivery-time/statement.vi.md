# Thời gian giao trung vị

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. Vài lượt giao bị kẹt xe hàng giờ, nên bộ phận vận hành báo cáo **trung vị**, không dùng trung bình.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `delivery_id` | INTEGER | mã lượt giao |
| `city` | TEXT | thành phố |
| `minutes` | INTEGER | thời gian giao (phút) |

## Yêu cầu

- Theo thành phố: `deliveries`, `median_minutes` = `PERCENTILE_CONT(0.5)` của minutes (số lượng chẵn thì là trung bình hai giá trị ở giữa), `p90_minutes` = `PERCENTILE_CONT(0.9)`, `avg_minutes` = trung bình. Làm tròn cả ba đến 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố |
| 2 | `deliveries` | số lượt giao |
| 3 | `median_minutes` | trung vị, 1 chữ số |
| 4 | `p90_minutes` | phân vị 90, 1 chữ số |
| 5 | `avg_minutes` | trung bình, 1 chữ số |

**Sắp xếp:** Theo `city` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| city | deliveries | median_minutes | p90_minutes | avg_minutes |
|---|---|---|---|---|
| Brightwater | 3 | 31 | 43 | 34.3 |
| Harbor | 6 | 29 | 43 | 31.2 |
| Lumora | 5 | 39 | 96.8 | 54.6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
