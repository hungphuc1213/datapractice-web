# Time to fill, tính cả vị trí còn trống

> Chủ đề: **Phân tích tuyển dụng** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Hai trong tám vị trí vẫn còn trống. Báo cáo cũ đơn giản là bỏ chúng ra. Báo cáo của bạn cho thấy các team thật sự đã chờ bao lâu.

## Dữ liệu

**Sheet `positions`** — 8 vị trí ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `position` | văn bản | Vị trí |
| B | `opened` | ngày | Ngày mở vị trí |
| C | `hire_applied` | ngày | Ngày nộp hồ sơ của người được tuyển (trống = chưa có) |
| D | `offer_accepted` | ngày | Ngày nhận offer (trống = chưa có) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `report_date` | ngày | Ngày báo cáo |
| B | `target_days` | số (nguyên) | Mục tiêu tính bằng ngày |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `positions` một dòng đáp án; `position` là tham chiếu tới `positions!A2`, `positions!A3`…

## Yêu cầu

- `days_open` = `offer_accepted` − `opened`. Với vị trí còn trống, đếm đến `report_date`.
- `time_to_hire` = `offer_accepted` − `hire_applied`. Chuỗi rỗng (`""`) với vị trí còn trống.
- `over_target` = `yes` khi `days_open` vượt `target_days`, với cả vị trí đã lấp **và** còn trống.

## Kết quả

Bảng đáp án (vùng A1:E9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `position` | Vị trí |
| 2 | `status` | Open hoặc Filled |
| 3 | `days_open` | số ngày chưa có người |
| 4 | `time_to_hire` | số ngày từ nộp hồ sơ đến nhận offer, chuỗi rỗng khi còn trống |
| 5 | `over_target` | yes hoặc no |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| position | status | days_open | time_to_hire | over_target |
|---|---|---|---|---|
| P201 | Filled | 60 | 41 | no |
| P202 | Filled | 55 | 27 | no |
| P203 | Open | 155 |  | yes |
| P204 | Filled | 79 | 39 | yes |
| P205 | Filled | 43 | 39 | no |
| P206 | Filled | 33 | 22 | no |
| P207 | Open | 138 |  | yes |
| P208 | Filled | 74 | 42 | yes |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
