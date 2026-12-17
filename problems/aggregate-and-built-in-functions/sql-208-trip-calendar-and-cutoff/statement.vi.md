# Tách ngày giờ chuyến và hạn chốt thưởng

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Nhóm tài chính lập lịch toàn bộ yêu cầu ở **Lumora**. Chương trình thưởng tài xế đóng vào ngày **2026-03-15** (ngày tham chiếu cố định - không dùng `CURRENT_DATE`).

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

- Chỉ lấy các chuyến có `city = 'Lumora'` (mọi hạng xe, mọi trạng thái).
- `request_date`: ngày (lịch) của `requested_at`, kiểu **DATE**.
- `iso_weekday`: thứ trong tuần theo ISO của `requested_at` (Thứ Hai = 1 … Chủ Nhật = 7), kiểu số nguyên.
- `day_type`: `'Weekend'` nếu là Thứ Bảy hoặc Chủ Nhật, ngược lại là `'Weekday'`.
- `request_hour`: giờ của `requested_at` (0-23), kiểu số nguyên.
- `month_start`: ngày đầu tiên của tháng chứa `request_date`, kiểu **DATE**.
- `is_month_end`: `'Yes'` nếu `request_date` là ngày cuối tháng (chú ý tháng có 28/30/31 ngày), ngược lại `'No'`.
- `payout_date`: `request_date` cộng **14 ngày**, kiểu **DATE**.
- `days_to_cutoff`: `DATE '2026-03-15' - request_date` tính bằng ngày (bằng 0 vào ngày chốt, âm sau ngày chốt).
- `weeks_to_cutoff`: `days_to_cutoff / 7` làm tròn **xuống** thành số nguyên (`FLOOR`), ví dụ 10 ngày → 1, -5 ngày → -1.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `trip_id` | Mã chuyến |
| 2 | `request_date` | Ngày đặt chuyến (DATE) |
| 3 | `iso_weekday` | 1 = Thứ Hai … 7 = Chủ Nhật |
| 4 | `day_type` | 'Weekend' / 'Weekday' |
| 5 | `request_hour` | Giờ 0-23 |
| 6 | `month_start` | Ngày đầu tháng (DATE) |
| 7 | `is_month_end` | 'Yes' / 'No' |
| 8 | `payout_date` | request_date + 14 ngày (DATE) |
| 9 | `days_to_cutoff` | Số ngày đến 2026-03-15 |
| 10 | `weeks_to_cutoff` | FLOOR(số ngày / 7) |

**Sắp xếp:** `requested_at` tăng dần, rồi `trip_id` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| trip_id | request_date | iso_weekday | day_type | request_hour | month_start | is_month_end | payout_date | days_to_cutoff | weeks_to_cutoff |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01-03 | 6 | Weekend | 8 | 2026-01-01 | No | 2026-01-17 | 71 | 10 |
| 2 | 2026-01-04 | 7 | Weekend | 18 | 2026-01-01 | No | 2026-01-18 | 70 | 10 |
| 3 | 2026-01-31 | 6 | Weekend | 23 | 2026-01-01 | Yes | 2026-02-14 | 43 | 6 |
| 4 | 2026-02-02 | 1 | Weekday | 7 | 2026-02-01 | No | 2026-02-16 | 41 | 5 |
| 5 | 2026-02-14 | 6 | Weekend | 12 | 2026-02-01 | No | 2026-02-28 | 29 | 4 |
| 6 | 2026-02-28 | 6 | Weekend | 9 | 2026-02-01 | Yes | 2026-03-14 | 15 | 2 |
| 7 | 2026-03-02 | 1 | Weekday | 0 | 2026-03-01 | No | 2026-03-16 | 13 | 1 |
| 8 | 2026-03-15 | 7 | Weekend | 17 | 2026-03-01 | No | 2026-03-29 | 0 | 0 |
| 9 | 2026-03-20 | 5 | Weekday | 19 | 2026-03-01 | No | 2026-04-03 | -5 | -1 |
| 10 | 2026-03-31 | 2 | Weekday | 13 | 2026-03-01 | Yes | 2026-04-14 | -16 | -3 |

## Ghi chú

- `EXTRACT(DOW ...)` coi Chủ Nhật = 0, `EXTRACT(ISODOW ...)` coi Chủ Nhật = 7.
- `requested_at::date` bỏ phần giờ; `DATE_TRUNC` và `date + INTERVAL` trả về TIMESTAMP, cần ép bằng `::date`.
- `DATE - DATE` trả về số ngày kiểu INTEGER; phép `/` số nguyên cắt phần thập phân về phía 0.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
