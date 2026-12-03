# Điểm RFM của khách đi xe

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm CRM muốn phân khúc khách bằng RFM để chạy chiến dịch kéo khách quay lại.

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

- **Làm sạch**: chỉ dùng các chuyến có `ride_status = 'completed'` và `rider_id` khác NULL.
- `snapshot_date` = **ngày đi hợp lệ muộn nhất trong dữ liệu + 1 ngày** (không dùng `CURRENT_DATE`).
- `recency_days` = số ngày từ chuyến hợp lệ gần nhất của khách đến `snapshot_date`. `frequency` = số `ride_id` khác nhau. `monetary` = tổng `fare`.
- Chấm điểm 1–5 bằng `NTILE(5)` (5 là tốt nhất):
  - `r_score`: `NTILE(5) OVER (ORDER BY recency_days DESC, rider_id ASC)`
  - `f_score`: `NTILE(5) OVER (ORDER BY frequency ASC, rider_id ASC)`
  - `m_score`: `NTILE(5) OVER (ORDER BY monetary ASC, rider_id ASC)`
  - (Bắt buộc có `rider_id ASC` để phân định khi bằng nhau, nếu không kết quả NTILE không ổn định.)
- `rfm_code` = 3 điểm ghép lại, ví dụ `'545'`.
- Kiến thức PostgreSQL hữu ích: `date + 1` cộng một ngày vào DATE, và `date_a - date_b` trả về số ngày kiểu INTEGER.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `recency_days` | Số ngày |
| 3 | `frequency` | Số chuyến |
| 4 | `monetary` | Tổng cước |
| 5 | `r_score` | 1–5 |
| 6 | `f_score` | 1–5 |
| 7 | `m_score` | 1–5 |
| 8 | `rfm_code` | TEXT, ví dụ `'545'` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/8 dòng)

| rider_id | recency_days | frequency | monetary | r_score | f_score | m_score | rfm_code |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 5 | 1000 | 4 | 5 | 3 | 453 |
| 2 | 4 | 4 | 3560 | 3 | 4 | 4 | 344 |
| 3 | 7 | 3 | 4739 | 3 | 3 | 5 | 335 |
| 4 | 25 | 2 | 292 | 2 | 2 | 2 | 222 |
| 5 | 71 | 1 | 210 | 1 | 1 | 2 | 112 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
