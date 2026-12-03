# Quý theo lịch và kỳ tài chính

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Năm tài chính của chủ khách sạn chạy từ 1/4 tới 31/3 và được đặt tên theo năm kết thúc (tháng 4/2026 - tháng 3/2027 = 2027).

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

- `cal_quarter` = `ROUNDUP(MONTH(d)/3, 0)` (tháng 3 = 1, tháng 4 = 2).
- `fiscal_year`: tháng 4-12 thuộc năm tài chính của năm dương lịch **kế tiếp**: `YEAR(EDATE(d, 9))`.
- `fiscal_quarter`: dời ngày **lùi** 3 tháng rồi lấy quý theo lịch: `ROUNDUP(MONTH(EDATE(d,-3))/3,0)`.

## Kết quả

Bảng đáp án (vùng A1:D16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `cal_quarter` | Quý theo lịch của check_in (1-4) |
| 3 | `fiscal_year` | Năm tài chính (tháng 4-tháng 3), đặt tên theo năm kết thúc |
| 4 | `fiscal_quarter` | Quý tài chính: tháng 4-6 = 1 … tháng 1-3 = 4 |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | cal_quarter | fiscal_year | fiscal_quarter |
|---|---|---|---|
| 23582 | 3 | 2027 | 2 |
| 23583 | 2 | 2027 | 1 |
| 23584 | 4 | 2027 | 3 |
| 23585 | 2 | 2027 | 1 |
| 23586 | 4 | 2027 | 3 |
| 23587 | 3 | 2027 | 2 |
| 23588 | 2 | 2027 | 1 |
| 23589 | 1 | 2027 | 4 |
| 23590 | 2 | 2027 | 1 |
| 23591 | 3 | 2027 | 2 |
| 23592 | 3 | 2027 | 2 |
| 23593 | 4 | 2027 | 3 |
| 23594 | 3 | 2027 | 2 |
| 23595 | 1 | 2026 | 4 |
| 23596 | 2 | 2027 | 1 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUNDUP`, `EDATE` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
