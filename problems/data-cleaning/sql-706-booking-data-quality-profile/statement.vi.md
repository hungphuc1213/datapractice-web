# Profile chất lượng dữ liệu đặt phòng

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Trước khi làm sạch bất cứ thứ gì, trưởng nhóm data engineering muốn một dòng kiểm tra sức khỏe của file xuất đặt phòng: có bao nhiêu dòng và mỗi cột thiếu bao nhiêu giá trị.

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

- Trả về **một dòng** gồm tổng số dòng và số giá trị bị thiếu của từng cột.
- Với các cột TEXT `guest_name`, `nationality`, `booking_status` và `check_in`, một giá trị bị **thiếu** khi là NULL **hoặc rỗng**. Một giá trị văn bản là **rỗng** khi là chuỗi rỗng hoặc chỉ chứa dấu cách. `NULLIF(TRIM(x), '')` biến giá trị rỗng thành NULL, nên `NULLIF(TRIM(x), '') IS NULL` đúng với cả giá trị NULL **và** rỗng.
- Với các cột INTEGER `guest_id` và `nightly_rate`, một giá trị bị thiếu khi là NULL. (Giá âm là sai, nhưng **không** phải bị thiếu.)
- Văn bản không hợp lệ nhưng không rỗng như `'TBD'` hay `'N/A'` **không** tính là thiếu.
- Một cột có thể thiếu ở mọi dòng; câu truy vấn vẫn phải chạy được.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_rows` | Số dòng trong `bookings` |
| 2 | `missing_guest_id` | `guest_id` là NULL |
| 3 | `missing_guest_name` | `guest_name` là NULL hoặc rỗng |
| 4 | `missing_nationality` | `nationality` là NULL hoặc rỗng |
| 5 | `missing_booking_status` | `booking_status` là NULL hoặc rỗng |
| 6 | `missing_nightly_rate` | `nightly_rate` là NULL |
| 7 | `missing_check_in` | `check_in` là NULL hoặc rỗng |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_rows | missing_guest_id | missing_guest_name | missing_nationality | missing_booking_status | missing_nightly_rate | missing_check_in |
|---|---|---|---|---|---|---|
| 20 | 1 | 3 | 1 | 1 | 2 | 2 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
