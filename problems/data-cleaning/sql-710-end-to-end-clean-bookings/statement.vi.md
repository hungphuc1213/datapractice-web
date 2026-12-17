# Bảng đặt phòng sạch: làm sạch từ đầu đến cuối

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Nhóm BI muốn một bảng đặt phòng sạch cho dashboard công suất phòng. Hãy kết hợp các quy tắc làm sạch dưới đây vào một câu truy vấn duy nhất.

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

Áp dụng các quy tắc sau (rỗng = chuỗi rỗng hoặc chỉ có dấu cách; `NULLIF(TRIM(x), '') IS NULL` đúng với cả NULL và giá trị rỗng):

1. **Loại trùng lượt đặt.** Bỏ các dòng có `guest_id` hoặc `hotel_id` là NULL. Đôi khi khách gửi cùng một lượt đặt (cùng `guest_id` **và** `hotel_id`) nhiều lần: chỉ giữ dòng có `created_at` sớm nhất cho mỗi cặp (`guest_id`, `hotel_id`); nếu nhiều dòng cùng `created_at` sớm nhất, giữ `booking_id` nhỏ nhất. Mọi cột khác bên dưới lấy từ dòng được giữ.
2. **`guest_name`**: `'Unknown Guest'` khi NULL hoặc rỗng, ngược lại là `INITCAP(TRIM(guest_name))` (ví dụ `'jae-won choi'` → `'Jae-Won Choi'`).
3. **`nationality`**: `'Unknown'` khi NULL hoặc rỗng. Ngược lại ánh xạ `key = LOWER(REPLACE(TRIM(nationality), '.', ''))`:

| Giá trị `key` | Quốc tịch sạch |
|---|---|
| `'vietnam'`, `'viet nam'`, `'vn'` | `'Vietnam'` |
| `'south korea'`, `'korea, south'`, `'republic of korea'`, `'kr'` | `'South Korea'` |
| `'japan'`, `'jp'` | `'Japan'` |

   Mọi giá trị khác → `TRIM(nationality)` (không thay đổi gì khác).
4. **`booking_status`** (các quy tắc xét từ trên xuống):

| Điều kiện (`key = LOWER(TRIM(booking_status))`) | Trạng thái sạch |
|---|---|
| `booking_status` là NULL hoặc rỗng | `'Unknown'` |
| `key` là `'confirmed'` hoặc `'confirm'` | `'Confirmed'` |
| `key` là `'cancelled'` hoặc `'canceled'` | `'Cancelled'` |
| `key` là `'no-show'` hoặc `'no show'` | `'No-Show'` |
| `key` là `'checked out'` hoặc `'checked-out'` | `'Checked Out'` |
| mọi giá trị khác | `INITCAP(TRIM(booking_status))`, ví dụ `' on HOLD'` → `'On Hold'`, `'noshow'` → `'Noshow'` |

5. **`nightly_rate`**: `0` khi NULL hoặc âm, ngược lại giữ nguyên (`0` vẫn là `0`).
6. **`check_in`** (DATE): bảng này chỉ chấp nhận **hai** định dạng, sau khi `TRIM`: `YYYY-MM-DD` và `DD/MM/YYYY` (ngày trước), đúng 4 / 2 / 2 chữ số. Ngày phải tồn tại được (năm 2000-2099, tháng 1-12, ngày có trong tháng đó, tính cả năm nhuận). Mọi trường hợp khác - giá trị thiếu, định dạng khác như `'9 Mar 2025'` hay `'2025.03.08'`, ngày không tồn tại như `'31/04/2025'` - đều thành NULL. Câu truy vấn không bao giờ được lỗi với dữ liệu xấu (`TO_DATE('2025-02-30', 'YYYY-MM-DD')` sinh lỗi trong PostgreSQL 16).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt phòng của dòng được giữ |
| 2 | `guest_id` | Mã khách |
| 3 | `guest_name` | Tên đã làm sạch |
| 4 | `nationality` | Quốc tịch sạch |
| 5 | `hotel_id` | Mã khách sạn |
| 6 | `booking_status` | Trạng thái sạch |
| 7 | `nightly_rate` | Giá đêm sạch (USD) |
| 8 | `check_in` | DATE, hoặc NULL |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (14/14 dòng)

| booking_id | guest_id | guest_name | nationality | hotel_id | booking_status | nightly_rate | check_in |
|---|---|---|---|---|---|---|---|
| 1 | 501 | Linh Pham | Vietnam | 1 | Confirmed | 85 | 2025-03-07 |
| 4 | 501 | Linh Pham | Vietnam | 4 | Cancelled | 0 | NULL |
| 2 | 502 | Jae-Won Choi | South Korea | 2 | Confirmed | 120 | 2025-03-07 |
| 7 | 502 | Jae-Won Choi | South Korea | 5 | No-Show | 140 | NULL |
| 9 | 503 | Aiko Tanaka | Thailand | 2 | Unknown | 110 | 2025-03-11 |
| 3 | 503 | Aiko Tanaka | Japan | 3 | Confirmed | 95 | NULL |
| 5 | 504 | Unknown Guest | Vietnam | 2 | Cancelled | 0 | NULL |
| 6 | 505 | Unknown Guest | South Korea | 3 | No-Show | 0 | NULL |
| 12 | 506 | Marco Bellini | Vietnam | 1 | Confirmed | 70 | 2025-03-11 |
| 10 | 507 | Sofia Reyes | Japan | 5 | On Hold | 150 | 2025-03-12 |
| 13 | 508 | Noor Haddad | Italia | 2 | Confirmed | 120 | NULL |
| 16 | 509 | Chloe Park | South Korea | 3 | Confirmed | 95 | 2024-02-29 |
| 17 | 510 | Tomas Novak | Unknown | 4 | Confirmed | 130 | NULL |
| 20 | 511 | Omar Diallo | South Korea | 5 | Checked Out | 0 | NULL |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
