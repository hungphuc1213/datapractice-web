# Thống nhất cách viết quốc tịch khách

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. Cùng một quốc tịch được viết theo nhiều cách (`'Viet Nam'`, `'VN'`, `' vietnam '`, `'Korea, South'`, `'K.R.'`). Nhóm Marketing đưa bạn danh sách chính thức các biến thể cần thống nhất; mọi giá trị khác phải giữ nguyên để họ xem lại sau.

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

- Tính một key chuẩn hóa cho mỗi lượt đặt: `key = LOWER(REPLACE(TRIM(nationality), '.', ''))` (bỏ khoảng trắng đầu/cuối, xóa **mọi** dấu chấm, chuyển sang chữ thường). Ví dụ: `' V.N. '` → `'vn'`.
- Ánh xạ key theo bảng này (key phải **đúng chính xác** một trong các giá trị đã liệt kê):

| Giá trị `key` | Quốc tịch sạch |
|---|---|
| `'vietnam'`, `'viet nam'`, `'vn'` | `'Vietnam'` |
| `'south korea'`, `'korea, south'`, `'republic of korea'`, `'kr'` | `'South Korea'` |
| `'japan'`, `'jp'` | `'Japan'` |

- Mọi giá trị khác được giữ **nguyên**: `nationality_clean` = `nationality` gốc, đúng như đã lưu. Bao gồm các quốc tịch khác (`'Thailand'`), cách viết không có trong danh sách (`'Viet-Nam'`, `'Korea South'`, `'viet  nam'` có hai dấu cách), giá trị rỗng và NULL (NULL vẫn là NULL).
- Mỗi lượt đặt một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt phòng |
| 2 | `nationality` | Giá trị `nationality` gốc |
| 3 | `nationality_clean` | Quốc tịch đã thống nhất |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| booking_id | nationality | nationality_clean |
|---|---|---|
| 1 | Vietnam | Vietnam |
| 2 | Korea, South | South Korea |
| 3 | Japan | Japan |
| 4 | Viet Nam | Vietnam |
| 5 | `' vietnam '` | Vietnam |
| 6 | KR | South Korea |
| 7 | South Korea | South Korea |
| 8 | VN | Vietnam |
| 9 | Thailand | Thailand |
| 10 | japan | Japan |
| 11 | Vietnam | Vietnam |
| 12 | Vietnam | Vietnam |
| 13 | Italia | Italia |
| 14 | Italia | Italia |
| 15 | `' vietnam '` | Vietnam |
| 16 | K.R. | South Korea |
| 17 | `'   '` | `'   '` |
| 18 | jp | Japan |
| 19 | Japan | Japan |
| 20 | Republic of Korea | South Korea |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Trong bảng ví dụ, giá trị văn bản có khoảng trắng đầu hoặc cuối được đặt trong dấu nháy, ví dụ `' vietnam '`.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
