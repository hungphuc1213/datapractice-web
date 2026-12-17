# Phân nhóm chuyến theo khoảng cách

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Nhóm định giá muốn biết có bao nhiêu chuyến hoàn thành rơi vào mỗi khoảng quãng đường và khách trả trung bình bao nhiêu ở mỗi khoảng.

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

- Chỉ chuyến **hoàn thành** (`status = 'completed'`).
- Xếp mỗi chuyến hoàn thành vào một `distance_band` (biên chính xác, đơn vị km):
  - `'Short'`: `distance_km < 3`
  - `'Medium'`: `3 <= distance_km <= 8`
  - `'Long'`: `8 < distance_km <= 15`
  - `'Very Long'`: `distance_km > 15`
  - `'Unknown'`: `distance_km` là NULL (mất GPS)
- Với mỗi khoảng có ít nhất một chuyến hoàn thành:
  - `trip_count`: số chuyến hoàn thành trong khoảng.
  - `avg_fare`: trung bình `fare`, làm tròn **2 chữ số thập phân**.
  - `avg_duration_min`: trung bình `duration_min`, làm tròn **1 chữ số thập phân**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `distance_band` | Short / Medium / Long / Very Long / Unknown |
| 2 | `trip_count` | Số chuyến hoàn thành trong khoảng |
| 3 | `avg_fare` | Cước trung bình, 2 chữ số thập phân |
| 4 | `avg_duration_min` | Thời lượng trung bình, 1 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| distance_band | trip_count | avg_fare | avg_duration_min |
|---|---|---|---|
| Long | 5 | 21.10 | 29.0 |
| Medium | 7 | 13.56 | 15.7 |
| Short | 3 | 3.20 | 7.3 |
| Unknown | 1 | 12.60 | 16.0 |
| Very Long | 1 | 22.40 | 30.0 |

## Ghi chú

- Nhóm theo biểu thức CASE (hoặc theo vị trí / alias của nó).
- Thứ tự các nhánh `WHEN` quan trọng: nhánh đúng đầu tiên được chọn.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
