# Điền tên khách bị thiếu

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Một số lượt đặt hoàn toàn không có tên khách, hoặc tên chỉ toàn dấu cách. Ki-ốt nhận phòng không thể in tên trống lên thẻ phòng, nên mỗi lượt đặt cần một tên sạch hoặc một tên thay thế.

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

- Tên bị **thiếu** khi `guest_name` là NULL hoặc rỗng. Một giá trị văn bản là **rỗng** khi là chuỗi rỗng hoặc chỉ chứa dấu cách. `NULLIF(TRIM(x), '')` biến giá trị rỗng thành NULL, nên `NULLIF(TRIM(x), '') IS NULL` đúng với cả giá trị NULL **và** rỗng.
- `guest_name` (kết quả): `'Unknown Guest'` khi thiếu tên, ngược lại là `INITCAP(TRIM(guest_name))`. Khoảng trắng bên trong tên giữ nguyên.
- `INITCAP` của PostgreSQL viết hoa chữ cái đầu mỗi từ và viết thường phần còn lại; một từ mới bắt đầu sau bất kỳ ký tự nào không phải chữ cái hay chữ số, nên `'jae-won choi'` → `'Jae-Won Choi'`.
- `name_filled` = `1` khi dùng tên thay thế, ngược lại `0`.
- Mỗi lượt đặt một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt phòng |
| 2 | `guest_name` | Tên sạch hoặc `'Unknown Guest'` |
| 3 | `name_filled` | `1` / `0` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| booking_id | guest_name | name_filled |
|---|---|---|
| 1 | Linh Pham | 0 |
| 2 | Jae-Won Choi | 0 |
| 3 | Aiko Tanaka | 0 |
| 4 | Linh Pham | 0 |
| 5 | Unknown Guest | 1 |
| 6 | Unknown Guest | 1 |
| 7 | Jae-Won Choi | 0 |
| 8 | Marco Bellini | 0 |
| 9 | Aiko Tanaka | 0 |
| 10 | Sofia Reyes | 0 |
| 11 | Walk-In Guest | 0 |
| 12 | Marco Bellini | 0 |
| 13 | Noor Haddad | 0 |
| 14 | Noor Haddad | 0 |
| 15 | Unknown Guest | 1 |
| 16 | Chloe Park | 0 |
| 17 | Tomas Novak | 0 |
| 18 | Hana Sato | 0 |
| 19 | Sofia Reyes | 0 |
| 20 | Omar Diallo | 0 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
