# Retention theo cohort tháng của khách đi xe

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Product muốn đo tỉ lệ giữ chân theo **cohort khách hàng**: khách được nhóm theo tháng của chuyến hoàn thành đầu tiên.

## Dữ liệu

**`rides`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ride_id` | INTEGER | Mã chuyến (khóa chính, duy nhất) |
| `rider_id` | INTEGER | Khách đi xe (FK → `riders.rider_id`), có thể NULL (chuyến trả bằng vé khách vãng lai dùng một lần) |
| `station_id` | INTEGER | Trạm xuất phát (FK → `stations.station_id`), có thể trỏ tới trạm không tồn tại |
| `ride_date` | DATE | Ngày đi |
| `fare` | INTEGER | Cước tính bằng cent Mỹ, luôn > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

## Yêu cầu

- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`. Bỏ qua các chuyến có `rider_id` là NULL.
- `cohort_month`: tháng của chuyến hoàn thành **đầu tiên** của khách, định dạng `'YYYY-MM'`. (Chuyến bị hủy / hoàn tiền không được tính, kể cả khi xảy ra sớm hơn.)
- `month_number`: số tháng lịch giữa tháng cohort và tháng hoạt động (cùng tháng = 0, tháng sau = 1, ...). Dùng **tháng lịch**: 2026-01-31 → 2026-02-01 là `month_number = 1`.
- `active_riders`: số khách **khác nhau** của cohort có ít nhất một chuyến hoàn thành trong tháng đó.
- `cohort_size`: số khách trong cohort. `retention_pct = ROUND(active_riders * 100.0 / cohort_size, 2)`.
- Chỉ xuất các cặp (cohort_month, month_number) có `active_riders > 0`.
- Các hàm PostgreSQL hữu ích: `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `EXTRACT(MONTH FROM d)`, `AGE(end, start)`, `TO_CHAR(d, 'YYYY-MM')`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort_month` | `'YYYY-MM'` |
| 2 | `month_number` | 0, 1, 2, ... |
| 3 | `cohort_size` | Số khách trong cohort |
| 4 | `active_riders` | Số khách hoạt động |
| 5 | `retention_pct` | Phần trăm, làm tròn 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/9 dòng)

| cohort_month | month_number | cohort_size | active_riders | retention_pct |
|---|---|---|---|---|
| 2025-11 | 0 | 3 | 3 | 100.00 |
| 2025-11 | 1 | 3 | 3 | 100.00 |
| 2025-11 | 2 | 3 | 2 | 66.67 |
| 2025-11 | 3 | 3 | 3 | 100.00 |
| 2025-12 | 0 | 2 | 2 | 100.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
