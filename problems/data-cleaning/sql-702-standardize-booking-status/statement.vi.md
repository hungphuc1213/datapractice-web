# Chuẩn hóa trạng thái đặt phòng

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Cột `booking_status` được gõ tay: `'Confirmed'`, `'CONFIRMED '`, `'confirm'`, `'cancelled'`, `'no show'`... Nhóm Revenue muốn một nhãn trạng thái sạch và số lượt đặt theo từng nhãn.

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

- Tạo trạng thái sạch cho mỗi lượt đặt theo các quy tắc dưới đây, xét **từ trên xuống** (`key` = `LOWER(TRIM(booking_status))`):

| Điều kiện (`key = LOWER(TRIM(booking_status))`) | Trạng thái sạch |
|---|---|
| `booking_status` là NULL hoặc rỗng | `'Unknown'` |
| `key` là `'confirmed'` hoặc `'confirm'` | `'Confirmed'` |
| `key` là `'cancelled'` hoặc `'canceled'` | `'Cancelled'` |
| `key` là `'no-show'` hoặc `'no show'` | `'No-Show'` |
| `key` là `'checked out'` hoặc `'checked-out'` | `'Checked Out'` |
| mọi giá trị khác | `INITCAP(TRIM(booking_status))`, ví dụ `' on HOLD'` → `'On Hold'`, `'noshow'` → `'Noshow'` |

- Key phải **đúng chính xác** một trong các giá trị đã liệt kê: `'no  show'` (hai dấu cách) hay `'noshow'` không có trong danh sách, nên rơi vào quy tắc cuối.
- Một giá trị văn bản là **rỗng** khi là chuỗi rỗng hoặc chỉ chứa dấu cách. `NULLIF(TRIM(x), '')` biến giá trị rỗng thành NULL, nên `NULLIF(TRIM(x), '') IS NULL` đúng với cả giá trị NULL **và** rỗng.
- Đếm số lượt đặt theo từng trạng thái sạch. Mỗi dòng của `bookings` được đếm đúng một lần (kể cả các dòng `'Unknown'`).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `status_clean` | Nhãn trạng thái sạch |
| 2 | `booking_count` | Số lượt đặt có nhãn đó |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| status_clean | booking_count |
|---|---|
| Unknown | 1 |
| Checked Out | 1 |
| Confirmed | 10 |
| On Hold | 2 |
| Cancelled | 3 |
| No-Show | 3 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
