# Tổng cước của từng khách (kể cả khách chưa đi)

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Bộ phận Tài chính cần bảng tổng hợp cước cho **mọi** khách, kể cả những người chưa trả một xu nào.

## Dữ liệu

**`riders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `rider_id` | INTEGER | Mã khách (khóa chính) |
| `rider_name` | TEXT | Tên khách |
| `home_district` | TEXT | Quận nơi ở |
| `joined_on` | DATE | Ngày khách đăng ký PedalGo |
| `invited_by` | INTEGER | `rider_id` của người đã mời khách này (FK → `riders.rider_id`), có thể NULL hoặc trỏ tới khách không tồn tại |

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

- Với mỗi khách trong `riders`, tính tổng cước và số chuyến hoàn thành.
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`.
- Khách không có chuyến hoàn thành: `total_fare = 0` và `completed_ride_count = 0` (không phải NULL).
- Tính cả các chuyến có `station_id` không tồn tại trong `stations` (bài này không cần bảng stations).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `rider_name` | Tên khách |
| 3 | `home_district` | Quận nơi ở |
| 4 | `total_fare` | Tổng `fare` của chuyến hoàn thành, 0 nếu không có |
| 5 | `completed_ride_count` | Số chuyến hoàn thành, 0 nếu không có |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/10 dòng)

| rider_id | rider_name | home_district | total_fare | completed_ride_count |
|---|---|---|---|---|
| 1 | Alice Carter | Old Quarter | 1000 | 5 |
| 2 | Ben Thompson | Riverbend | 3560 | 4 |
| 3 | Chloe Lee | Old Quarter | 4739 | 3 |
| 4 | Daniel Price | Hillcrest | 292 | 2 |
| 5 | Grace Hall | Riverbend | 210 | 1 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
