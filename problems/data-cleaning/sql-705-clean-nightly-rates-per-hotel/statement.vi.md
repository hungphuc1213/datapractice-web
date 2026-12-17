# Làm sạch giá phòng mỗi đêm theo khách sạn

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Bộ phận Tài chính muốn tổng giá đêm đã đặt của mỗi khách sạn, nhưng `nightly_rate` có lỗi: giá âm do lỗi hoàn tiền và NULL do nguồn dữ liệu đối tác bị hỏng.

## Dữ liệu

**`bookings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `booking_id` | INTEGER | Mã đặt phòng (khóa chính, duy nhất). Mã đến từ nhiều nguồn, nên mã nhỏ hơn **không** có nghĩa là đặt sớm hơn |
| `guest_id` | INTEGER | Mã tài khoản khách, có thể NULL (khách vãng lai hoặc đặt qua đại lý không có tài khoản) |
| `guest_name` | TEXT | Tên khách như đã gõ: chữ hoa thường và khoảng trắng không thống nhất, có thể NULL hoặc rỗng |
| `nationality` | TEXT | Quốc tịch khách dạng văn bản tự do, ví dụ `'Vietnam'`, `'Viet Nam'`, `'VN'`, `' vietnam '`, `'Korea, South'`, `'KR'`; có thể NULL hoặc rỗng |
| `hotel_id` | INTEGER | Khách sạn (FK → `hotels.hotel_id`), có thể NULL hoặc trỏ tới khách sạn không tồn tại |
| `booking_status` | TEXT | Trạng thái dạng văn bản tự do, ví dụ `'Confirmed'`, `'CONFIRMED '`, `'confirm'`, `'cancelled'`, `'no show'`; có thể NULL hoặc rỗng |
| `nightly_rate` | INTEGER | Giá mỗi đêm (USD); `0` = đêm miễn phí (voucher); có thể âm (lỗi hệ thống) hoặc NULL |
| `check_in` | TEXT | Ngày nhận phòng lưu dạng **văn bản** với nhiều định dạng, ví dụ `'2025-03-07'`, `'07/03/2025'`, `'2025.03.07'`, `'7 Mar 2025'`; có thể không hợp lệ (`'TBD'`, `'2025-02-30'`), NULL hoặc rỗng |
| `created_at` | TIMESTAMP | Thời điểm bản ghi vào hệ thống (không bao giờ NULL); hai bản ghi có thể trùng giá trị |

**`hotels`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `hotel_id` | INTEGER | Mã khách sạn (khóa chính) |
| `hotel_name` | TEXT | Tên khách sạn |
| `city` | TEXT | Thành phố |

## Yêu cầu

- Một mức giá **không hợp lệ** khi `nightly_rate` là NULL hoặc âm (`< 0`). `0` là giá **hợp lệ** (đêm miễn phí bằng voucher).
- Giá sạch = `0` với giá không hợp lệ, ngược lại là `nightly_rate`.
- Với **mọi** khách sạn trong `hotels`, kể cả khách sạn không có lượt đặt nào:
  - `booking_count` = số lượt đặt của khách sạn (mọi trạng thái),
  - `invalid_rate_count` = số lượt đặt trong đó có giá không hợp lệ,
  - `clean_rate_total` = tổng các giá sạch.
  - Khách sạn không có lượt đặt hiển thị `0` ở cả ba cột (không phải NULL).
- Bỏ qua các lượt đặt có `hotel_id` là NULL hoặc không tồn tại trong `hotels`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hotel_id` | Mã khách sạn |
| 2 | `hotel_name` | Tên khách sạn |
| 3 | `booking_count` | Số lượt đặt |
| 4 | `invalid_rate_count` | Số lượt đặt có giá không hợp lệ |
| 5 | `clean_rate_total` | Tổng giá đêm sạch (USD) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| hotel_id | hotel_name | booking_count | invalid_rate_count | clean_rate_total |
|---|---|---|---|---|
| 4 | Lantern Bay Resort | 2 | 1 | 130 |
| 5 | Skyline Nest | 4 | 1 | 440 |
| 6 | Willow Garden Hostel | 0 | 0 | 0 |
| 3 | Cedar Loft Hotel | 4 | 0 | 290 |
| 2 | Maple Court Suites | 6 | 2 | 470 |
| 1 | Harborlight Inn | 4 | 0 | 285 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
