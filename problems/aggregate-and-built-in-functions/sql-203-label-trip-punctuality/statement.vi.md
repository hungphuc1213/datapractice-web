# Gắn nhãn chuyến đúng giờ hay trễ

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Bảng `trips` chứa mọi yêu cầu đặt xe, kể cả các chuyến bị hủy hoặc khách không xuất hiện. Ứng dụng của khách hiển thị huy hiệu đúng giờ bên cạnh mỗi chuyến ở **Brightwater**, so sánh thời lượng đã hứa với thời lượng thực tế.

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

- Chỉ dùng các chuyến có `city = 'Brightwater'` (mọi hạng xe, mọi trạng thái).
- `punctuality`:
  - `'Early'` khi `duration_min < eta_min`
  - `'Late'` khi `duration_min > eta_min`
  - `'On Time'` khi `duration_min = eta_min`
  - `'Not Completed'` khi `duration_min` là NULL
- `eta_gap_min`: chênh lệch tuyệt đối `|duration_min - eta_min|` (0 khi đúng giờ, NULL khi không hoàn thành).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `trip_id` | Mã chuyến |
| 2 | `service_tier` | Hạng xe |
| 3 | `status` | Trạng thái chuyến |
| 4 | `punctuality` | 'Early' / 'Late' / 'On Time' / 'Not Completed' |
| 5 | `eta_gap_min` | Chênh lệch tuyệt đối tính bằng phút |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| trip_id | service_tier | status | punctuality | eta_gap_min |
|---|---|---|---|---|
| 11 | Car | completed | On Time | 0 |
| 12 | Car | completed | Late | 3 |
| 13 | Bike | completed | Early | 1 |
| 14 | Car | completed | Early | 3 |
| 15 | Car | cancelled | Not Completed | NULL |
| 16 | Car | completed | On Time | 0 |
| 17 | Car XL | no_show | Not Completed | NULL |
| 18 | Car XL | completed | Late | 6 |
| 19 | Bike | cancelled | Not Completed | NULL |

## Ghi chú

- Mọi phép so sánh với NULL đều không đúng cũng không sai - nhánh `ELSE` sẽ bắt trường hợp này.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
