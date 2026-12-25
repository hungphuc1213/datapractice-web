# Bảng tính OEE cho sáu ca

> Chủ đề: **Sản xuất và OEE** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Các trưởng ca muốn một bảng tính chỉ cần nhập một ca là thấy ngay nên cải tiến thành phần nào.

## Dữ liệu

**Sheet `shifts`** — 6 ca ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `shift` | văn bản | Ca |
| B | `shift_min` | số (nguyên) | Độ dài ca (phút) |
| C | `break_min` | số (nguyên) | Nghỉ theo kế hoạch |
| D | `downtime_min` | số (nguyên) | Hỏng máy và đổi mã hàng |
| E | `ideal_cycle_min` | số (2 chữ số thập phân) | Số phút lý tưởng mỗi sản phẩm |
| F | `total_units` | số (nguyên) | Số sản phẩm làm ra |
| G | `scrap_units` | số (nguyên) | Số sản phẩm lỗi |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `shifts` một dòng đáp án; `shift` là tham chiếu tới `shifts!A2`, `shifts!A3`…

## Yêu cầu

- Thời gian kế hoạch = `shift_min` − `break_min`. Thời gian chạy = kế hoạch − `downtime_min`.
- `performance` = `ideal_cycle_min` × `total_units` ÷ thời gian chạy.
- `oee` = availability × performance × quality. `weakest` = thành phần nhỏ nhất.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `shift` | Ca |
| 2 | `availability` | thời gian chạy ÷ kế hoạch, 4 chữ số |
| 3 | `performance` | cycle lý tưởng × sản phẩm ÷ thời gian chạy, 4 chữ số |
| 4 | `quality` | đạt ÷ tổng, 4 chữ số |
| 5 | `oee` | tích của ba thành phần, 3 chữ số |
| 6 | `weakest` | Availability, Performance hoặc Quality |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| shift | availability | performance | quality | oee | weakest |
|---|---|---|---|---|---|
| S1 | 0.9733 | 0.8265 | 0.9061 | 0.729 | Performance |
| S2 | 0.8023 | 0.9226 | 0.9938 | 0.736 | Availability |
| S3 | 0.9747 | 0.7453 | 1 | 0.726 | Performance |
| S4 | 0.8178 | 0.837 | 0.9221 | 0.631 | Availability |
| S5 | 0.9608 | 0.698 | 0.9181 | 0.616 | Performance |
| S6 | 0.6593 | 0.6826 | 0.9177 | 0.413 | Availability |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `MIN` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
