# Ngày và giờ khách tới

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Dấu thời gian là số ngày cộng một phần của ngày (0.5 = 12:00). Nhận phòng mở lúc 14:00 và ca đêm bắt đầu lúc 22:00.

## Dữ liệu

**Sheet `bookings`** — 15 lượt đặt phòng ở dòng 2-16 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `booking_id` | số (nguyên) | Mã đặt phòng |
| B | `booked_on` | ngày | Ngày đặt phòng |
| C | `check_in` | ngày | Ngày nhận phòng |
| D | `check_out` | ngày | Ngày trả phòng (khách không ngủ đêm đó) |
| E | `nightly_rate` | số (2 chữ số thập phân) | Giá một đêm (USD) |
| F | `status` | văn bản | Confirmed hoặc Cancelled |
| G | `arrival_at` | ngày giờ | Ngày giờ khách tới quầy lễ tân |
| H | `member_since` | ngày | Ngày khách tham gia câu lạc bộ thành viên |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `report_date` | ngày | Ngày lập báo cáo (dùng thay cho TODAY()) |
| B | `cancel_days` | số (nguyên) | Được hủy miễn phí tới trước ngày nhận phòng bấy nhiêu ngày |
| C | `month_start` | ngày | Ngày đầu của tháng được phân tích |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D16** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi lượt đặt phòng một dòng đáp án, theo thứ tự của sheet `bookings` (dòng 2 của Answer = dòng 2 của `bookings`); `booking_id` là tham chiếu tới `bookings!A2`, `bookings!A3`…

## Yêu cầu

- `arrival_date` = ngày không kèm giờ: `INT(arrival_at)` (làm tròn xuống, không làm tròn tới ngày gần nhất).
- `arrival_hour` = giờ chẵn, `HOUR(arrival_at)` (14:30 -> 14).
- `slot`: giờ **>= 22** -> "Night", giờ < 14 -> "Early", còn lại "Standard".

## Kết quả

Bảng đáp án (vùng A1:D16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `arrival_date` | Phần ngày của arrival_at |
| 3 | `arrival_hour` | Giờ của arrival_at (0-23) |
| 4 | `slot` | "Early" (trước 14:00), "Night" (từ 22:00) hoặc "Standard" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | arrival_date | arrival_hour | slot |
|---|---|---|---|
| 24427 | 2026-09-04 | 12 | Early |
| 24428 | 2026-08-19 | 19 | Standard |
| 24429 | 2026-07-03 | 18 | Standard |
| 24430 | 2026-07-19 | 17 | Standard |
| 24431 | 2026-08-06 | 12 | Early |
| 24432 | 2026-08-28 | 18 | Standard |
| 24433 | 2026-08-27 | 13 | Early |
| 24434 | 2026-07-01 | 18 | Standard |
| 24435 | 2026-08-10 | 16 | Standard |
| 24436 | 2026-07-22 | 13 | Early |
| 24437 | 2026-07-04 | 18 | Standard |
| 24438 | 2026-07-02 | 13 | Early |
| 24439 | 2026-07-26 | 15 | Standard |
| 24440 | 2026-07-12 | 19 | Standard |
| 24441 | 2026-08-28 | 18 | Standard |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INT`, `HOUR` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
