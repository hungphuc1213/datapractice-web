# Trạm có doanh thu trên trung bình

> Chủ đề: **Subquery & CTE** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Network muốn tìm các trạm nổi bật để lắp thêm trụ xe.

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

- Bước 1: tính doanh thu (tổng `fare` hoàn thành) của mỗi trạm **có trong `stations`** và có ít nhất một chuyến hoàn thành.
- Bước 2: chỉ giữ các trạm có doanh thu **lớn hơn** (>) doanh thu trung bình của các trạm ở bước 1.
- Một chuyến **hoàn thành** là chuyến có `ride_status = 'completed'`.
- Gợi ý: dùng CTE cho bước 1.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_id` | Mã trạm |
| 2 | `station_name` | Tên trạm |
| 3 | `revenue` | Doanh thu |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| station_id | station_name | revenue |
|---|---|---|
| 104 | Elm Street | 7490 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
