# Lượt đặt đầu tiên của mỗi khách

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Nhóm Loyalty muốn biết mỗi tài khoản khách đến với StayNest qua lượt đặt nào đầu tiên. Vì dữ liệu từ đại lý đối tác đến trễ và mã đến từ nhiều nguồn, "đầu tiên" phải xác định theo `created_at`, không theo `booking_id`.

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

## Yêu cầu

- Bỏ qua các dòng có `guest_id` là NULL.
- Với mỗi `guest_id`, giữ **đúng một** dòng: dòng có `created_at` sớm nhất.
- Phân định khi bằng nhau: nếu nhiều dòng của cùng khách có cùng `created_at` sớm nhất, giữ dòng có **`booking_id` nhỏ nhất**.
- Mẹo: `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` với `ORDER BY` đầy đủ cho kết quả ổn định.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `guest_id` | Mã khách |
| 2 | `booking_id` | Mã đặt phòng của dòng được giữ |
| 3 | `hotel_id` | Khách sạn của dòng được giữ |
| 4 | `created_at` | `created_at` của dòng được giữ |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (11/11 dòng)

| guest_id | booking_id | hotel_id | created_at |
|---|---|---|---|
| 501 | 1 | 1 | 2025-02-10 09:15:00 |
| 502 | 2 | 2 | 2025-02-11 10:02:00 |
| 503 | 3 | 3 | 2025-02-12 18:30:00 |
| 504 | 5 | 2 | 2025-02-14 21:10:00 |
| 505 | 6 | 3 | 2025-02-15 11:00:00 |
| 506 | 12 | 1 | 2025-02-05 08:00:00 |
| 507 | 10 | 5 | 2025-02-17 09:00:00 |
| 508 | 13 | 2 | 2025-02-18 19:00:00 |
| 509 | 16 | 3 | 2024-01-20 20:00:00 |
| 510 | 17 | 4 | 2025-02-19 17:20:00 |
| 511 | 20 | 5 | 2025-02-21 21:45:00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
