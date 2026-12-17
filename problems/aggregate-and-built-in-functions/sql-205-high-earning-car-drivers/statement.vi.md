# Tài xế ô tô có thu nhập cao (WHERE vs HAVING)

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Nhóm hỗ trợ tài xế muốn mời các tài xế **ô tô** chạy nhiều, thu nhập cao vào chương trình cao cấp.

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

- Chỉ xét chuyến **hoàn thành** (`status = 'completed'`) của các hạng ô tô (`service_tier` là `'Car'` hoặc `'Car XL'`), ở mọi thành phố. Lọc các dòng này **trước khi** nhóm.
- Nhóm theo `driver_id`.
- `car_trips`: số chuyến như vậy; `total_fare`: tổng `fare`; `avg_fare`: trung bình `fare`, làm tròn **2 chữ số thập phân** (`ROUND(x::numeric, 2)`).
- Chỉ giữ tài xế có **ít nhất 3** chuyến như vậy **và** cước trung bình **ít nhất 12.00** (so sánh với trung bình **chưa làm tròn**; `>= 12` tính cả đúng 12.00).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `driver_id` | Tài xế |
| 2 | `car_trips` | Số chuyến ô tô hoàn thành |
| 3 | `total_fare` | Tổng cước |
| 4 | `avg_fare` | Cước trung bình, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| driver_id | car_trips | total_fare | avg_fare |
|---|---|---|---|
| 101 | 4 | 58.00 | 14.50 |
| 104 | 3 | 36.00 | 12.00 |

## Ghi chú

- `WHERE` lọc dòng trước khi nhóm; `HAVING` lọc nhóm sau khi tổng hợp.
- Trung bình 11.996 hiển thị là 12.00 sau khi làm tròn nhưng vẫn nhỏ hơn 12.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
