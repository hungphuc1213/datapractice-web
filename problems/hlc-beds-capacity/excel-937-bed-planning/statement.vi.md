# Thêm giường hay rút ngắn ngày nằm viện?

> Chủ đề: **Giường bệnh và số ngày nằm viện** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Ban quản lý có kinh phí cho vài giường nữa. Ở một số khoa, số giường cũng sẽ đủ nếu bệnh nhân không phải chờ giấy tờ và được về sớm hơn.

## Dữ liệu

**Sheet `wards`** — 6 khoa ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `ward` | văn bản | Khoa |
| B | `admissions` | số (nguyên) | Số ca nhập viện mỗi tháng |
| C | `alos_days` | numeric(8,4) | Số ngày nằm viện trung bình |
| D | `beds` | số (nguyên) | Số giường hiện có |
| E | `alos_target` | numeric(8,4) | Số ngày nằm viện mà bác sĩ đánh giá là khả thi và an toàn |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `days` | số (nguyên) | Số ngày trong tháng |
| B | `target_occupancy` | numeric(8,4) | Công suất giường tối đa khi lập kế hoạch |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `wards` một dòng đáp án; `ward` là tham chiếu tới `wards!A2`, `wards!A3`…

## Yêu cầu

- `beds_needed` = số ca nhập viện × số ngày nằm viện / số ngày trong tháng / công suất mục tiêu, làm tròn **lên**.
- Nửa bệnh nhân vẫn cần trọn một giường.
- `plan`: gap từ 0 trở lên → `Enough beds`; đủ khi dùng `alos_target` → `Shorten the stay`; còn lại `Add beds`.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ward` | Khoa |
| 2 | `occupancy` | số ngày nằm viện ÷ số ngày giường có sẵn, 4 chữ số |
| 3 | `beds_needed` | số giường cần ở mức công suất mục tiêu, số nguyên |
| 4 | `gap` | số giường hiện có − số giường cần |
| 5 | `beds_with_target` | số giường cần khi rút ngắn ngày nằm viện |
| 6 | `plan` | `Enough beds`, `Shorten the stay` hoặc `Add beds` |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| ward | occupancy | beds_needed | gap | beds_with_target | plan |
|---|---|---|---|---|---|
| ICU | 0.9891 | 13 | -2 | 13 | Add beds |
| Internal | 0.8882 | 36 | -2 | 31 | Shorten the stay |
| Maternity | 0.5673 | 14 | 6 | 13 | Enough beds |
| Orthopedics | 0.8021 | 26 | 1 | 22 | Enough beds |
| Pediatrics | 0.651 | 16 | 4 | 14 | Enough beds |
| Surgery | 0.9496 | 36 | -4 | 32 | Shorten the stay |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUNDUP`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
