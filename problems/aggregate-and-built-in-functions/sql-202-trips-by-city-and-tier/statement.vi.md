# Số chuyến theo thành phố và hạng dịch vụ

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Nhóm định giá muốn so sánh nhu cầu, số chuyến hoàn thành, cước và tip cho từng hạng xe ở từng thành phố.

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

- Nhóm các chuyến theo `city` **và** `service_tier` (một dòng cho mỗi tổ hợp có trong bảng, mọi trạng thái).
- Một chuyến là **hoàn thành** khi `status = 'completed'` (khi đó `fare` và `tip` khác NULL).
- `trips_requested`: số chuyến trong nhóm (mọi trạng thái).
- `trips_completed`: số chuyến hoàn thành trong nhóm.
- `total_fare`: tổng `fare`; `total_tips`: tổng `tip`. Nếu nhóm không có chuyến hoàn thành nào, hiển thị **0** (không phải NULL) cho cả hai.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `service_tier` | Hạng xe |
| 3 | `trips_requested` | Mọi yêu cầu của nhóm |
| 4 | `trips_completed` | Chuyến hoàn thành của nhóm |
| 5 | `total_fare` | Tổng cước, 0 nếu không có |
| 6 | `total_tips` | Tổng tip, 0 nếu không có |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| city | service_tier | trips_requested | trips_completed | total_fare | total_tips |
|---|---|---|---|---|---|
| Kessel Bay | Car XL | 1 | 0 | 0 | 0 |
| Brightwater | Bike | 2 | 1 | 3.80 | 0.00 |
| Lumora | Car XL | 2 | 1 | 24.00 | 0.00 |
| Kessel Bay | Bike | 3 | 2 | 7.30 | 0.00 |
| Brightwater | Car XL | 2 | 1 | 33.50 | 5.00 |
| Brightwater | Car | 5 | 4 | 67.60 | 4.50 |
| Kessel Bay | Car | 2 | 2 | 39.20 | 1.20 |
| Lumora | Car | 6 | 5 | 66.40 | 6.50 |
| Lumora | Bike | 2 | 1 | 3.20 | 0.00 |

## Ghi chú

- `SUM` trên toàn giá trị NULL trả về NULL, không phải 0.
- Lọc `status = 'completed'` ở `WHERE` sẽ loại luôn các yêu cầu bạn cần đếm.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
