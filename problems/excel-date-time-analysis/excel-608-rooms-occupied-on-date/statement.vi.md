# Số phòng có khách vào một ngày

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Khách chiếm một phòng vào đêm ngày D khi `check_in` <= D < `check_out`.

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

## Sheet Answer

Điền công thức vào các ô được tô màu **B2:B5** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- Khách đã tới: `check_in` **<=** D (`"<="&$A2`; tới trong ngày đó vẫn tính).
- Khách chưa đi: `check_out` **>** D (ngày trả phòng không phải một đêm).
- Chỉ tính `status` = "Confirmed".

## Kết quả

Bảng đáp án (vùng A1:B5), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `night_of` | Đêm được phân tích (đã điền sẵn: các Thứ Bảy của tháng 7/2026) |
| 2 | `rooms_occupied` | Số lượt đặt Confirmed có khách ở đêm đó |

**Thứ tự dòng:** Mỗi nhãn ở cột A một dòng (đã điền sẵn).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| night_of | rooms_occupied |
|---|---|
| 2026-07-04 | 1 |
| 2026-07-11 | 3 |
| 2026-07-18 | 0 |
| 2026-07-25 | 1 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `COUNTIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
