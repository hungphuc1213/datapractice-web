# Số ngày làm việc để chuẩn bị

> Chủ đề: **Phân tích ngày & giờ** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`. Đặt phòng theo đoàn cần văn phòng xử lý trước ngày tới. Văn phòng nghỉ cuối tuần và các ngày trong sheet `holidays`.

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

**Sheet `holidays`** — 5 ngày nghỉ ở dòng 2-6

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `holiday` | ngày | Ngày nghỉ (văn phòng khách sạn đóng cửa) |
| B | `name` | văn bản | Tên |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `report_date` | ngày | Ngày lập báo cáo (dùng thay cho TODAY()) |
| B | `cancel_days` | số (nguyên) | Được hủy miễn phí tới trước ngày nhận phòng bấy nhiêu ngày |
| C | `month_start` | ngày | Ngày đầu của tháng được phân tích |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B16** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi lượt đặt phòng một dòng đáp án, theo thứ tự của sheet `bookings` (dòng 2 của Answer = dòng 2 của `bookings`); `booking_id` là tham chiếu tới `bookings!A2`, `bookings!A3`…

## Yêu cầu

- Đếm số ngày **làm việc** (Thứ Hai-Thứ Sáu) bằng `NETWORKDAYS(bắt_đầu, kết_thúc, ngày_nghỉ)`, tính cả hai đầu.
- Loại các ngày nghỉ trong `holidays!A2:A6` (đối số thứ 3).
- Vùng ngày nghỉ là **tuyệt đối** (`holidays!$A$2:$A$6`).

## Kết quả

Bảng đáp án (vùng A1:B16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `booking_id` | `booking_id` ở cùng dòng của `bookings` |
| 2 | `working_days` | Số ngày làm việc từ booked_on tới check_in (tính cả hai đầu), trừ cuối tuần và ngày nghỉ |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| booking_id | working_days |
|---|---|
| 25571 | 9 |
| 25572 | 14 |
| 25573 | 10 |
| 25574 | 28 |
| 25575 | 18 |
| 25576 | 19 |
| 25577 | 24 |
| 25578 | 18 |
| 25579 | 10 |
| 25580 | 18 |
| 25581 | 26 |
| 25582 | 10 |
| 25583 | 14 |
| 25584 | 9 |
| 25585 | 9 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `NETWORKDAYS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
