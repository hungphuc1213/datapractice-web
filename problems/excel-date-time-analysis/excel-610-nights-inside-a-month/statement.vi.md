# Số đêm nằm trong một tháng (tình huống tổng hợp)

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Báo cáo lãi lỗ tháng chỉ tính các đêm nằm **trong** tháng của `settings!C2` (tháng 8/2026); kỳ ở có thể bắt đầu từ tháng 7 hoặc kết thúc vào tháng 9.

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

- Giai đoạn được tính bắt đầu ở ngày **muộn hơn** giữa `check_in` và ngày 1 của tháng: `MAX(check_in, settings!$C$2)`.
- Nó kết thúc ở ngày **sớm hơn** giữa `check_out` và ngày 1 của tháng sau: `MIN(check_out, EOMONTH(settings!$C$2,0)+1)`.
- Kỳ ở nằm ngoài tháng cho **0**, không bao giờ âm: `MAX(0, kết_thúc − bắt_đầu)`.

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `nights_in_month` | Số đêm của kỳ ở nằm trong tháng của settings!C2 |
| 3 | `revenue_in_month` | nights_in_month × nightly_rate |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | nights_in_month | revenue_in_month |
|---|---|---|
| 27706 | 2 | 368.16 |
| 27707 | 5 | 460.35 |
| 27708 | 4 | 285.08 |
| 27709 | 1 | 171.82 |
| 27710 | 2 | 401.12 |
| 27711 | 5 | 607.45 |
| 27712 | 4 | 526.08 |
| 27713 | 1 | 121.57 |
| 27714 | 3 | 284.73 |
| 27715 | 4 | 229.48 |
| 27716 | 2 | 137.62 |
| 27717 | 3 | 230.85 |
| 27718 | 5 | 279.95 |
| 27719 | 2 | 105.26 |
| 27720 | 1 | 121.76 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MAX`, `MIN`, `EOMONTH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
