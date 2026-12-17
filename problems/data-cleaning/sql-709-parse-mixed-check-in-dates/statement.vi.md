# Chuẩn hóa ngày nhận phòng nhiều định dạng

> Chủ đề: **Làm sạch dữ liệu bằng SQL** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại StayNest, một nền tảng đặt phòng khách sạn (hư cấu). Dữ liệu đặt phòng được xuất từ website, ứng dụng di động, các đại lý du lịch đối tác và nhân viên lễ tân, và không ai kiểm tra dữ liệu đầu vào: cùng một giá trị được viết theo nhiều cách, vài trường bị trống và một số con số vô lý. `check_in` được lưu dạng TEXT và mỗi kênh viết một kiểu. Trước khi phân tích công suất phòng, nhóm cần một cột DATE thật và một nhãn cho biết mỗi giá trị có đọc được hay không.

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

- Làm việc trên giá trị đã cắt khoảng trắng `TRIM(check_in)`.
- **Thiếu**: `check_in` là NULL hoặc rỗng → `check_in_date` = NULL, `date_status` = `'missing'`. Một giá trị văn bản là **rỗng** khi là chuỗi rỗng hoặc chỉ chứa dấu cách. `NULLIF(TRIM(x), '')` biến giá trị rỗng thành NULL, nên `NULLIF(TRIM(x), '') IS NULL` đúng với cả giá trị NULL **và** rỗng.
- Chấp nhận bốn định dạng sau (**toàn bộ** giá trị đã cắt khoảng trắng phải khớp):

| Định dạng | Ví dụ | Ý nghĩa |
|---|---|---|
| `YYYY-MM-DD` | `2025-03-07` | năm-tháng-ngày |
| `YYYY.MM.DD` | `2025.03.07` | năm.tháng.ngày |
| `DD/MM/YYYY` | `07/03/2025` | **ngày**/tháng/năm → ngày 7 tháng 3 năm 2025 |
| `D Mon YYYY` | `7 Mar 2025` | ngày, tên tháng tiếng Anh viết tắt 3 chữ cái, năm |

- Ở các định dạng số, `YYYY` đúng 4 chữ số còn `MM`, `DD` đúng 2 chữ số (`'2025-3-7'`, `'7/3/2025'`, `'2025.3.7'` và `'07/03/25'` không hợp lệ).
- Ở định dạng `D Mon YYYY`: ngày có 1 hoặc 2 chữ số, một dấu cách, tên tháng viết tắt 3 chữ cái (`Jan`, `Feb`, `Mar`, `Apr`, `May`, `Jun`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec`) với **chữ hoa thường bất kỳ**, một dấu cách, năm 4 chữ số. Tên tháng đầy đủ (`'7 March 2025'`), cách viết tắt khác (`'7 Sept 2025'`), thứ tự khác (`'Mar 15 2025'`) và thừa dấu cách bên trong (`'7  Mar 2025'`) đều không hợp lệ.
- Ngày còn phải **tồn tại được**: năm từ `2000` đến `2099`, tháng từ `1` đến `12`, và ngày phải có trong tháng đó (tháng Tư có 30 ngày; tháng Hai có 29 ngày vào năm nhuận, ngược lại 28, nên `2024-02-29` hợp lệ còn `2025-02-29` không hợp lệ; ngày `00` không hợp lệ).
- Giá trị **hợp lệ** → `check_in_date` = DATE đó, `date_status` = `'valid'`.
- Mọi giá trị không thiếu khác (ví dụ `'TBD'`, `'2025-02-30'`, `'2025-13-01'`, `'1999-12-31'`) → `check_in_date` = NULL, `date_status` = `'invalid'`.
- **Quan trọng:** câu truy vấn **không bao giờ được lỗi** với dữ liệu xấu. Trong PostgreSQL 16, `TO_DATE('2025-02-30', 'YYYY-MM-DD')` và `'2025-02-30'::DATE` sinh lỗi và cả câu truy vấn thất bại. Hãy kiểm tra trước: so mẫu bằng biểu thức chính quy (`~`, `~*`), tách năm / tháng / ngày, kiểm tra khoảng giá trị rồi mới dựng ngày (ví dụ bằng `make_date(y, m, d)` bên trong `CASE`). `pg_input_is_valid('2025-02-30', 'date')` (trả về `false` thay vì báo lỗi) cũng có thể giúp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | Mã đặt phòng |
| 2 | `check_in` | Văn bản `check_in` gốc |
| 3 | `check_in_date` | DATE, hoặc NULL |
| 4 | `date_status` | `'valid'` / `'missing'` / `'invalid'` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| booking_id | check_in | check_in_date | date_status |
|---|---|---|---|
| 1 | 2025-03-07 | 2025-03-07 | valid |
| 2 | 07/03/2025 | 2025-03-07 | valid |
| 3 | 2025.03.08 | 2025-03-08 | valid |
| 4 | 9 Mar 2025 | 2025-03-09 | valid |
| 5 | TBD | NULL | invalid |
| 6 | 2025-02-30 | NULL | invalid |
| 7 | NULL | NULL | missing |
| 8 | 2025-03-11 | 2025-03-11 | valid |
| 9 | 11/03/2025 | 2025-03-11 | valid |
| 10 | `'2025-03-12 '` | 2025-03-12 | valid |
| 11 | `'  '` | NULL | missing |
| 12 | 2025-03-11 | 2025-03-11 | valid |
| 13 | 14 mar 2025 | 2025-03-14 | valid |
| 14 | 14 mar 2025 | 2025-03-14 | valid |
| 15 | TBD | NULL | invalid |
| 16 | 29/02/2024 | 2024-02-29 | valid |
| 17 | Mar 15 2025 | NULL | invalid |
| 18 | 2025-13-01 | NULL | invalid |
| 19 | 2025-03-12 | 2025-03-12 | valid |
| 20 | 31/04/2025 | NULL | invalid |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
- Trong bảng ví dụ, giá trị văn bản có khoảng trắng đầu hoặc cuối được đặt trong dấu nháy, ví dụ `' vietnam '`.
- Khoảng trắng đầu và cuối của giá trị văn bản trong kết quả được bộ chấm bỏ qua, nhưng chữ hoa thường và khoảng trắng bên trong thì không.
