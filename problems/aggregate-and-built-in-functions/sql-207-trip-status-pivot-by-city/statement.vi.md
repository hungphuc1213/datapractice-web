# Chuyến hoàn thành, bị hủy và khách không đến theo thành phố

> Chủ đề: **Hàm tổng hợp & hàm có sẵn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Đội vận hành muốn mỗi thành phố một dòng, đặt các kết quả yêu cầu cạnh nhau, kèm tần suất khách tip.

## Dữ liệu

**`trips`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `trip_id` | INTEGER | Mã chuyến (khóa chính) |
| `city` | TEXT | Thành phố nơi đặt chuyến (giá trị sạch, ví dụ `'Lumora'`, `'Brightwater'`) |
| `service_tier` | TEXT | `'Bike'` / `'Car'` / `'Car XL'` |
| `driver_id` | INTEGER | Mã tài xế được gán; NULL khi chuyến bị hủy trước khi có tài xế |
| `requested_at` | TIMESTAMP | Ngày giờ khách đặt chuyến |
| `status` | TEXT | `'completed'` / `'cancelled'` / `'no_show'` (khách không xuất hiện) |
| `distance_km` | NUMERIC(8,2) | Quãng đường đã chạy (km); NULL với chuyến không hoàn thành, và với vài chuyến hoàn thành (mất GPS) |
| `eta_min` | INTEGER | Thời lượng chuyến (phút) hứa với khách lúc đặt, không bao giờ NULL |
| `duration_min` | INTEGER | Thời lượng thực tế (phút); NULL đúng khi chuyến không hoàn thành |
| `fare` | NUMERIC(8,2) | Cước khách trả (USD); NULL đúng khi chuyến không hoàn thành |
| `tip` | NUMERIC(8,2) | Tiền tip (USD) (`0.00` khi không tip); NULL đúng khi chuyến không hoàn thành |
| `rating` | INTEGER | Đánh giá của khách 1-5; NULL khi chuyến không hoàn thành hoặc khách không đánh giá |
| `promo_code` | TEXT | Mã khuyến mãi đã dùng, NULL nếu không có |

## Yêu cầu

- Mỗi `city` có trong bảng một dòng (mọi hạng xe; thành phố chưa có chuyến hoàn thành nào vẫn phải xuất hiện).
- `total_requests`: mọi chuyến của thành phố.
- `completed_trips` / `cancelled_trips` / `no_show_trips`: số chuyến có `status` là `'completed'` / `'cancelled'` / `'no_show'`. Hiển thị 0 khi không có.
- Một chuyến **có tip** khi `tip > 0` (tip `0.00` không tính là tip).
- `tipped_pct`: `100 * số chuyến có tip / completed_trips`, tính có phần thập phân và làm tròn **1 chữ số thập phân** (`ROUND(x::numeric, 1)`). Khi `completed_trips = 0` trả về **NULL** (không bao giờ chia cho 0).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `total_requests` | Mọi yêu cầu |
| 3 | `completed_trips` | Hoàn thành |
| 4 | `cancelled_trips` | Bị hủy |
| 5 | `no_show_trips` | Khách không xuất hiện |
| 6 | `tipped_pct` | % chuyến hoàn thành có tip, 1 chữ số thập phân, NULL khi không có chuyến hoàn thành |

**Sắp xếp:** `city` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| city | total_requests | completed_trips | cancelled_trips | no_show_trips | tipped_pct |
|---|---|---|---|---|---|
| Brightwater | 9 | 6 | 2 | 1 | 66.7 |
| Kessel Bay | 6 | 4 | 1 | 1 | 25.0 |
| Lumora | 10 | 7 | 2 | 1 | 57.1 |

## Ghi chú

- Dùng `COUNT(*) FILTER (WHERE ...)` hay `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` đều được.
- Trong PostgreSQL `7 / 2` ra `3` với số nguyên; nhân với `100.0` để giữ phần thập phân.
- `NULLIF(x, 0)` trả về NULL khi `x = 0`, nên phép chia sẽ ra NULL.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
