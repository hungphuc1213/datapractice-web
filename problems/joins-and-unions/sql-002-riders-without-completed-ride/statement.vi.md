# Khách chưa có chuyến nào hoàn thành

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm CRM muốn gửi voucher đi xe miễn phí cho những người đã đăng ký PedalGo nhưng chưa từng hoàn thành chuyến nào.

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

- Liệt kê các khách **chưa có chuyến hoàn thành nào**.
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`.
- Khách chỉ có chuyến `cancelled` / `refunded` vẫn là chưa từng hoàn thành chuyến → phải xuất hiện.
- Lưu ý: `rides.rider_id` có thể NULL.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `rider_name` | Tên khách |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| rider_id | rider_name |
|---|---|
| 8 | Laura Bell |
| 10 | Nina Patel |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
