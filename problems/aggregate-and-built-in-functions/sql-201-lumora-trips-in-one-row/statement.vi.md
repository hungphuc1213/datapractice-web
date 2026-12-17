# Tổng quan KPI chuyến xe trong một dòng

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Quản lý thành phố **Lumora** muốn một dòng tóm tắt toàn bộ yêu cầu đặt xe trong thành phố cho báo cáo tháng.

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

- Chỉ dùng các chuyến có `city = 'Lumora'` (mọi hạng xe, mọi trạng thái).
- Một chuyến là **hoàn thành** khi `fare` khác NULL (`fare` là NULL đúng với chuyến bị hủy và khách không xuất hiện). Một chuyến **có đánh giá** khi `rating` khác NULL.
- Trả về đúng **một dòng** gồm:
  - `total_trips`: số yêu cầu đặt xe (mọi trạng thái).
  - `completed_trips`: số chuyến hoàn thành.
  - `rated_trips`: số chuyến có đánh giá.
  - `total_fare`: tổng `fare` của các chuyến hoàn thành.
  - `avg_fare`: trung bình `fare` **chỉ tính trên chuyến hoàn thành**, làm tròn **2 chữ số thập phân** (`ROUND(x::numeric, 2)`).
  - `avg_rating`: trung bình `rating` **chỉ tính trên chuyến có đánh giá**, làm tròn **2 chữ số thập phân**.
  - `max_distance_km`: `distance_km` dài nhất của một chuyến.
  - `first_request_at` / `last_request_at`: `requested_at` sớm nhất và muộn nhất (tính cả mọi trạng thái).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_trips` | Mọi yêu cầu ở Lumora |
| 2 | `completed_trips` | Số chuyến có cước |
| 3 | `rated_trips` | Số chuyến có đánh giá |
| 4 | `total_fare` | Tổng cước |
| 5 | `avg_fare` | Cước trung bình của chuyến hoàn thành, 2 chữ số thập phân |
| 6 | `avg_rating` | Đánh giá trung bình của chuyến có đánh giá, 2 chữ số thập phân |
| 7 | `max_distance_km` | Quãng đường dài nhất |
| 8 | `first_request_at` | Yêu cầu sớm nhất |
| 9 | `last_request_at` | Yêu cầu muộn nhất |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_trips | completed_trips | rated_trips | total_fare | avg_fare | avg_rating | max_distance_km | first_request_at | last_request_at |
|---|---|---|---|---|---|---|---|---|
| 10 | 7 | 6 | 93.60 | 13.37 | 4.33 | 15.00 | 2026-01-03 08:15:00 | 2026-03-31 13:00:00 |

## Ghi chú

- `COUNT(*)` đếm số dòng, `COUNT(column)` bỏ qua NULL - hãy chọn có chủ đích.
- `AVG`, `SUM`, `MIN`, `MAX` bỏ qua giá trị NULL.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
