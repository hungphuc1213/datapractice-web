# Số ngày tới khi nhận phòng

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Bộ phận buồng phòng lên kế hoạch cho tuần tới tính từ ngày báo cáo.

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

- `days_to_checkin` = `check_in` − `settings!$A$2` (tuyệt đối: cùng một ngày báo cáo cho mọi dòng; không dùng `TODAY()`).
- "This week" = từ 0 tới **7** ngày nữa, tính cả 7.
- Giá trị âm là "Past": kiểm tra `< 0` **trước tiên**.

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `days_to_checkin` | check_in − report_date |
| 3 | `bucket` | "Past", "This week" (0-7 ngày) hoặc "Later" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | days_to_checkin | bucket |
|---|---|---|
| 27129 | 32 | Later |
| 27130 | 26 | Later |
| 27131 | 16 | Later |
| 27132 | 13 | Later |
| 27133 | 29 | Later |
| 27134 | 39 | Later |
| 27135 | 31 | Later |
| 27136 | 29 | Later |
| 27137 | 19 | Later |
| 27138 | 33 | Later |
| 27139 | 16 | Later |
| 27140 | 2 | This week |
| 27141 | 32 | Later |
| 27142 | 25 | Later |
| 27143 | 28 | Later |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
