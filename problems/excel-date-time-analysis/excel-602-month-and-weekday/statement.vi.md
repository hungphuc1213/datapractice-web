# Đầu tháng và thứ trong tuần của ngày nhận phòng

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Đội doanh thu nhóm lượt nhận phòng theo tháng và theo thứ trong tuần.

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

- `month_start` = ngày **đầu tiên** của tháng nhận phòng: `DATE(YEAR(d), MONTH(d), 1)`.
- `weekday_no` dùng `WEEKDAY(d, 2)`: **Thứ Hai = 1** … Chủ nhật = 7.
- `day_type` = "Weekend" chỉ cho Thứ Bảy và Chủ nhật (`>= 6`).

## Kết quả

Bảng đáp án (vùng A1:D16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `month_start` | Ngày đầu của tháng nhận phòng |
| 3 | `weekday_no` | Thứ của check_in, Thứ Hai = 1 … Chủ nhật = 7 |
| 4 | `day_type` | "Weekend" (Thứ Bảy, Chủ nhật) hoặc "Weekday" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | month_start | weekday_no | day_type |
|---|---|---|---|
| 24011 | 2026-01-01 | 3 | Weekday |
| 24012 | 2026-07-01 | 7 | Weekend |
| 24013 | 2026-06-01 | 3 | Weekday |
| 24014 | 2026-03-01 | 2 | Weekday |
| 24015 | 2026-07-01 | 3 | Weekday |
| 24016 | 2026-10-01 | 1 | Weekday |
| 24017 | 2026-11-01 | 2 | Weekday |
| 24018 | 2026-07-01 | 2 | Weekday |
| 24019 | 2026-01-01 | 2 | Weekday |
| 24020 | 2026-11-01 | 7 | Weekend |
| 24021 | 2026-02-01 | 7 | Weekend |
| 24022 | 2026-03-01 | 1 | Weekday |
| 24023 | 2026-05-01 | 1 | Weekday |
| 24024 | 2026-03-01 | 1 | Weekday |
| 24025 | 2026-12-01 | 5 | Weekday |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `DATE`, `WEEKDAY` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
