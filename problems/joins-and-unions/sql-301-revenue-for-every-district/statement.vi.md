# Doanh thu của mọi quận (kể cả quận chưa có doanh thu)

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Mỗi thành phố được chia thành các **quận** và mỗi trạm thuộc về một quận. Cho buổi đánh giá quý, nhóm Network muốn mỗi quận một dòng báo cáo, kể cả quận chưa có trạm hoặc có trạm nhưng chưa từng có chuyến hoàn thành, để thấy rõ các quận yếu.

## Dữ liệu

**`districts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `district_id` | INTEGER | Mã quận (khóa chính) |
| `district_name` | TEXT | Tên quận (hai quận ở hai thành phố khác nhau có thể trùng tên) |
| `city` | TEXT | Thành phố |

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | INTEGER | Mã trạm (khóa chính) |
| `station_name` | TEXT | Tên trạm |
| `station_type` | TEXT | Loại khu vực mà trạm phục vụ |
| `district_id` | INTEGER | Quận (FK → `districts.district_id`), có thể NULL hoặc trỏ tới quận không tồn tại |

**`rides`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ride_id` | INTEGER | Mã chuyến (khóa chính, duy nhất) |
| `rider_id` | INTEGER | Khách đi xe (FK → `riders.rider_id`), có thể NULL (chuyến trả bằng vé khách vãng lai dùng một lần) |
| `station_id` | INTEGER | Trạm xuất phát (FK → `stations.station_id`), có thể NULL hoặc trỏ tới trạm không tồn tại |
| `ride_date` | DATE | Ngày đi |
| `fare` | INTEGER | Cước tính bằng cent Mỹ, luôn > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

## Yêu cầu

- Trả về đúng **một dòng cho mỗi quận** trong `districts` (nhóm theo `district_id`, không theo tên).
- Chỉ tính chuyến **hoàn thành**: `ride_status = 'completed'`.
- Một chuyến thuộc về một quận thông qua trạm của nó: `rides.station_id` → `stations.district_id` → `districts.district_id`.
- Bỏ qua các chuyến không gắn được với quận nào (`station_id` NULL hoặc không xác định, trạm có `district_id` NULL hoặc không xác định). `rider_id` không quan trọng (chuyến vé vãng lai có `rider_id` NULL vẫn được tính).
- `station_count` = số trạm khác nhau trong quận có **ít nhất một chuyến hoàn thành** (trạm không có chuyến hoàn thành nào không được đếm).
- `ride_count` = số chuyến hoàn thành; `total_revenue` = tổng `fare` của chúng. Các chuyến trông giống hệt nhau nhưng khác `ride_id` là các chuyến riêng biệt.
- Quận không có chuyến hoàn thành nào vẫn phải xuất hiện với `0` ở cả ba con số (không phải NULL).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `district_id` | Mã quận |
| 2 | `district_name` | Tên quận |
| 3 | `station_count` | Số trạm khác nhau có chuyến hoàn thành |
| 4 | `ride_count` | Số chuyến hoàn thành |
| 5 | `total_revenue` | Tổng `fare` của chuyến hoàn thành, 0 nếu không có |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| district_id | district_name | station_count | ride_count | total_revenue |
|---|---|---|---|---|
| 1 | Riverside | 2 | 4 | 97 |
| 2 | Old Town | 1 | 2 | 42 |
| 3 | Tech Park | 0 | 0 | 0 |
| 4 | University | 1 | 1 | 35 |
| 5 | Airport | 0 | 0 | 0 |

## Ghi chú

- `a JOIN b RIGHT JOIN c` giữ mọi dòng của `c`; `c LEFT JOIN b LEFT JOIN a` cùng ý tưởng nhưng đổi chỗ các bảng. Hãy nghĩ xem đặt điều kiện lọc `ride_status` ở đâu: một điều kiện trong `WHERE` trên cột của phía có thể thiếu sẽ xóa mất các dòng mà outer join đã giữ lại.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
