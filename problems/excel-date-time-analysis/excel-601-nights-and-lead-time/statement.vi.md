# Số đêm, thời gian đặt trước và doanh thu lưu trú

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Bộ phận quản lý doanh thu muốn ba chỉ số cơ bản cho mỗi lượt đặt.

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

- `nights` = `check_out` − `check_in` (ở từ ngày 3 tới ngày 5 là 2 đêm).
- `lead_days` = `check_in` − `booked_on` (dương: khách đặt trước bao lâu).
- `stay_revenue` = `nights` × `nightly_rate`: dùng lại B2, hoặc đặt phép trừ trong ngoặc.

## Kết quả

Bảng đáp án (vùng A1:D16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `nights` | check_out − check_in |
| 3 | `lead_days` | Số ngày từ lúc đặt tới lúc nhận phòng |
| 4 | `stay_revenue` | nights × nightly_rate |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | nights | lead_days | stay_revenue |
|---|---|---|---|
| 27246 | 1 | 39 | 162.64 |
| 27247 | 2 | 23 | 259.42 |
| 27248 | 3 | 43 | 543.75 |
| 27249 | 5 | 30 | 822.85 |
| 27250 | 2 | 9 | 433.3 |
| 27251 | 1 | 5 | 97.37 |
| 27252 | 1 | 15 | 82.79 |
| 27253 | 4 | 21 | 197.32 |
| 27254 | 1 | 5 | 215.41 |
| 27255 | 6 | 2 | 1053.84 |
| 27256 | 6 | 40 | 585.96 |
| 27257 | 2 | 21 | 390.44 |
| 27258 | 5 | 20 | 426.9 |
| 27259 | 2 | 15 | 199.6 |
| 27260 | 5 | 42 | 1039.15 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
