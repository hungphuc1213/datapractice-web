# Hạn hủy phòng và hạn thanh toán hóa đơn

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Khách doanh nghiệp được hủy miễn phí tới trước ngày nhận phòng `cancel_days` ngày và thanh toán hóa đơn vào cuối tháng sau kỳ lưu trú.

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

Điền công thức vào các ô được tô màu **A2:C16** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi lượt đặt phòng một dòng đáp án, theo thứ tự của sheet `bookings` (dòng 2 của Answer = dòng 2 của `bookings`); `booking_id` là tham chiếu tới `bookings!A2`, `bookings!A3`…

## Yêu cầu

- `cancel_deadline` = `check_in` − `settings!$B$2` ngày (trước ngày nhận phòng).
- `invoice_due` = ngày cuối của tháng **sau** tháng trả phòng: `EOMONTH(check_out, 1)`.
- Tháng lập hóa đơn tính theo **check_out**, không phải check_in.

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `cancel_deadline` | check_in − cancel_days |
| 3 | `invoice_due` | Ngày cuối của tháng sau tháng trả phòng |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | cancel_deadline | invoice_due |
|---|---|---|
| 25411 | 2026-09-16 | 2026-10-31 |
| 25412 | 2026-09-04 | 2026-10-31 |
| 25413 | 2026-07-13 | 2026-08-31 |
| 25414 | 2026-08-05 | 2026-09-30 |
| 25415 | 2026-09-06 | 2026-10-31 |
| 25416 | 2026-09-01 | 2026-10-31 |
| 25417 | 2026-07-29 | 2026-09-30 |
| 25418 | 2026-07-24 | 2026-09-30 |
| 25419 | 2026-07-20 | 2026-08-31 |
| 25420 | 2026-08-30 | 2026-10-31 |
| 25421 | 2026-09-04 | 2026-10-31 |
| 25422 | 2026-08-20 | 2026-09-30 |
| 25423 | 2026-07-29 | 2026-09-30 |
| 25424 | 2026-09-14 | 2026-10-31 |
| 25425 | 2026-09-10 | 2026-10-31 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `EOMONTH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
