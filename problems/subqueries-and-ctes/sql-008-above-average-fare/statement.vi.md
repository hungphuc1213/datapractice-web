# Chuyến có cước cao hơn mức trung bình

> Chủ đề: **Subquery & CTE** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Pricing muốn xem các chuyến có cước cao hơn mức thông thường.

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

- Tìm các chuyến hoàn thành có `fare` **lớn hơn** (>) cước trung bình của **mọi chuyến hoàn thành**.
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`. Chuyến bị hủy / hoàn tiền không được tính vào trung bình.
- Giữ cả các chuyến có `rider_id` là NULL.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ride_id` | Mã chuyến |
| 2 | `rider_id` | Khách |
| 3 | `fare` | Cước |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| ride_id | rider_id | fare |
|---|---|---|
| 1004 | 3 | 4500 |
| 1011 | 2 | 2990 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
