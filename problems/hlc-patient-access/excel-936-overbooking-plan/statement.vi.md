# Nên nhận thêm bao nhiêu lịch hẹn?

> Chủ đề: **Lịch hẹn và thời gian chờ** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Đã gửi tin nhắn nhắc hẹn mà vẫn có bệnh nhân không đến. Các phòng khám muốn nhận thêm một ít lịch mà không làm hành lang chật kín.

## Dữ liệu

**Sheet `clinics`** — 6 phòng khám ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `clinic` | văn bản | Phòng khám |
| B | `slots` | số (nguyên) | Số khung giờ mỗi ngày |
| C | `booked_90d` | số (nguyên) | Số lịch hẹn 90 ngày qua (không tính lịch đã hủy) |
| D | `missed_90d` | số (nguyên) | Số bệnh nhân không đến |
| E | `fee` | số (nguyên) | Phí mỗi lượt khám (nghìn VND) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `clinics` một dòng đáp án; `clinic` là tham chiếu tới `clinics!A2`, `clinics!A3`…

## Yêu cầu

- `extra_bookings`: số lịch nhận = số khung giờ / (1 − no-show rate), làm tròn **xuống**, trừ đi số khung giờ. Số bệnh nhân dự kiến không được vượt số khung giờ.
- Bệnh nhân nhận thêm cũng vắng hẹn như những người khác, nên đừng chỉ cộng đúng số khung trống.
- `fees_recovered` = số lịch nhận thêm × (1 − no-show rate) × phí.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `clinic` | Phòng khám |
| 2 | `no_show_rate` | số lượt vắng ÷ số lịch hẹn, 4 chữ số |
| 3 | `empty_slots` | số khung giờ trống mỗi ngày nếu không nhận dư, 1 chữ số |
| 4 | `extra_bookings` | số lịch nhận thêm mỗi ngày, số nguyên |
| 5 | `expected_patients` | số bệnh nhân dự kiến mỗi ngày, 1 chữ số |
| 6 | `fees_recovered` | phí thu thêm mỗi ngày, 0 chữ số |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| clinic | no_show_rate | empty_slots | extra_bookings | expected_patients | fees_recovered |
|---|---|---|---|---|---|
| Cardiology | 0.0625 | 2.8 | 3 | 45 | 478 |
| Dermatology | 0.246 | 11.1 | 14 | 44.5 | 4645 |
| Eye clinic | 0.1685 | 4.9 | 5 | 28.3 | 665 |
| Orthopedics | 0.1287 | 5.4 | 6 | 41.8 | 2562 |
| Pediatrics | 0.0304 | 1.5 | 1 | 47.5 | 339 |
| ENT | 0.1931 | 4.4 | 5 | 22.6 | 767 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `ROUNDDOWN` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
