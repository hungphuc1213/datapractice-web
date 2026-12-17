# Lượt đặt phòng trùng lặp hoàn toàn

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Một lỗi gửi lại (retry) trong API đối tác đã gửi lặp một số lượt đặt vài giây sau đó với `booking_id` mới. Nhóm dữ liệu muốn tìm các bản sao y hệt này trước khi xóa.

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

- Các **cột nghiệp vụ** là `guest_id`, `guest_name`, `nationality`, `hotel_id`, `booking_status`, `nightly_rate` và `check_in` (mọi cột trừ `booking_id` và `created_at`).
- Hai dòng là **trùng lặp y hệt** khi mọi cột nghiệp vụ giống nhau **đúng như đã lưu**: không cắt khoảng trắng, không đổi chữ hoa thường (`'Tomas Novak'` và `'TOMAS NOVAK'` là hai giá trị khác nhau). NULL được coi là bằng NULL trong cùng một cột.
- Trả về một dòng cho mỗi nhóm trùng lặp y hệt có **ít nhất 2 dòng**:
  - `keep_booking_id` = `booking_id` nhỏ nhất của nhóm,
  - `copies` = số dòng trong nhóm,
  - `duplicate_booking_ids` = mọi `booking_id` của nhóm theo thứ tự tăng dần, nối bằng dấu phẩy, không có dấu cách, ví dụ `'5,15'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `keep_booking_id` | `booking_id` nhỏ nhất của nhóm |
| 2 | `copies` | Số dòng trong nhóm |
| 3 | `duplicate_booking_ids` | TEXT, ví dụ `'5,15'` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| keep_booking_id | copies | duplicate_booking_ids |
|---|---|---|
| 5 | 2 | 5,15 |
| 13 | 2 | 13,14 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
