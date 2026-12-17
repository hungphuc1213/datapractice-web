# Doanh thu theo loại trạm

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Network muốn biết mỗi **loại trạm** mang lại bao nhiêu doanh thu.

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

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | INTEGER | Mã trạm (khóa chính) |
| `station_name` | TEXT | Tên trạm |
| `station_type` | TEXT | Loại khu vực mà trạm phục vụ |

## Yêu cầu

- Tính tổng doanh thu và số chuyến hoàn thành cho mỗi `station_type`.
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`.
- Chỉ tính các chuyến có `station_id` tồn tại trong `stations` (chuyến từ trạm không xác định bị bỏ qua).
- Loại trạm không có chuyến hoàn thành nào **không** được xuất hiện.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_type` | Loại trạm |
| 2 | `total_revenue` | Tổng `fare` |
| 3 | `ride_count` | Số chuyến hoàn thành |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| station_type | total_revenue | ride_count |
|---|---|---|
| Food Court | 817 | 10 |
| Market Street | 1620 | 5 |
| Residential | 7490 | 2 |
| Stadium | 540 | 3 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
