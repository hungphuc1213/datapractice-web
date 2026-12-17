# Top 3 khách theo tổng cước (tính cả đồng hạng)

> Chủ đề: **Subquery & CTE** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Loyalty muốn tặng vé năm miễn phí cho top 3 khách trả nhiều tiền nhất. Nếu bằng nhau, mọi người bằng điểm đều được tặng.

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

- Tính tổng cước các chuyến hoàn thành của mỗi khách (bỏ qua `rider_id` NULL).
- Xếp hạng khách bằng **`RANK()`** theo tổng cước, cao nhất trước (tổng bằng nhau → cùng hạng và hạng tiếp theo bị bỏ qua, ví dụ 1, 2, 2, 4).
- Giữ mọi khách có `fare_rank <= 3` (có thể nhiều hơn 3 dòng khi có bằng nhau).
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `rider_name` | Tên khách |
| 3 | `total_fare` | Tổng cước hoàn thành |
| 4 | `fare_rank` | Hạng từ `RANK()` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| rider_id | rider_name | total_fare | fare_rank |
|---|---|---|---|
| 1 | Alice Carter | 1000 | 3 |
| 2 | Ben Thompson | 3560 | 2 |
| 3 | Chloe Lee | 4739 | 1 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
