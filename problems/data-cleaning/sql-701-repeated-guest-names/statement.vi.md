# Tên khách xuất hiện nhiều lần

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Hồ sơ khách chưa bao giờ được liên kết giữa các kênh, nên cùng một người xuất hiện với tên gõ hơi khác nhau (`'Linh Pham'`, `'LINH PHAM'`, `'  linh pham '`). Trước khi làm báo cáo khách quay lại, nhóm CRM muốn danh sách các tên xuất hiện trong nhiều hơn một lượt đặt phòng.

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

- Chuẩn hóa mỗi tên thành `LOWER(TRIM(guest_name))`: bỏ khoảng trắng đầu và cuối, rồi chuyển sang chữ thường. Hai tên là **giống nhau** khi giá trị đã chuẩn hóa bằng nhau.
- Khoảng trắng **bên trong** tên được so sánh nguyên trạng: `'grace  kim'` (hai dấu cách) là tên khác với `'grace kim'`.
- Bỏ qua các lượt đặt có `guest_name` là NULL hoặc rỗng. Một giá trị văn bản là **rỗng** khi là chuỗi rỗng hoặc chỉ chứa dấu cách. `NULLIF(TRIM(x), '')` biến giá trị rỗng thành NULL, nên `NULLIF(TRIM(x), '') IS NULL` đúng với cả giá trị NULL **và** rỗng.
- Trả về mọi tên đã chuẩn hóa xuất hiện trong **nhiều hơn một** lượt đặt (nhiều hơn một dòng). Bài này không dùng `guest_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `clean_name` | Tên đã chuẩn hóa `LOWER(TRIM(guest_name))` |
| 2 | `booking_count` | Số lượt đặt có tên đã chuẩn hóa đó |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| clean_name | booking_count |
|---|---|
| linh pham | 2 |
| noor haddad | 2 |
| jae-won choi | 2 |
| marco bellini | 2 |
| sofia reyes | 2 |
| aiko tanaka | 2 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
