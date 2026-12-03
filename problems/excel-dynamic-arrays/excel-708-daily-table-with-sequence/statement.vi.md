# Bảng doanh thu theo ngày với SEQUENCE

> Chủ đề: **Mảng động** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu. Biểu đồ theo ngày cần mỗi ngày lịch một dòng, kể cả ngày không có đơn.

## Dữ liệu

**Sheet `sales`** — 20 đơn ở dòng 2-21 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `order_id` | số (nguyên) | Mã đơn |
| B | `event` | văn bản | Tên sự kiện |
| C | `city` | văn bản | Thành phố tổ chức |
| D | `tickets` | số (nguyên) | Số vé trong đơn |
| E | `amount` | số (2 chữ số thập phân) | Số tiền đã trả (USD) |
| F | `order_date` | ngày | Ngày đặt |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `city` | văn bản | Thành phố cần phân tích |
| B | `min_tickets` | số (nguyên) | Quy mô đơn nhỏ nhất cần quan tâm |
| C | `top_n` | số (nguyên) | Số đơn hiển thị trong danh sách top |
| D | `start_date` | ngày | Ngày đầu của bảng theo ngày |
| E | `days` | số (nguyên) | Số ngày trong bảng theo ngày |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B12** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Viết **một** công thức ở A2; nó tự tràn xuống (và sang phải). Để trống các ô còn lại: có giá trị chắn đường sẽ gây #SPILL!.

## Yêu cầu

- Cột A bắt đầu từ `settings!$D$2` (một ngày) và tăng mỗi lần 1 ngày: `SEQUENCE(số_dòng, 1, bắt_đầu, 1)`.
- Số dòng là `settings!$E$2`.
- Cột B = doanh thu: `SUMIFS` của `amount` cho từng ngày trong danh sách (một công thức: `LET` + `HSTACK`).

## Kết quả

Bảng đáp án (vùng A1:B12), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `day` | Từng ngày từ start_date, trong `days` ngày |
| 2 | `revenue` | Số tiền các đơn của ngày đó (0 nếu không có) |

**Thứ tự dòng:** Mỗi ngày một dòng, bắt đầu từ start_date; các dòng trống bên dưới được bỏ qua.

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| day | revenue |
|---|---|
| 2026-10-03 | 533.42 |
| 2026-10-04 | 2517.82 |
| 2026-10-05 | 694.21 |
| 2026-10-06 | 829.37 |
| 2026-10-07 | 856.61 |
| 2026-10-08 | 0 |
| 2026-10-09 | 737.18 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SEQUENCE`, `SUMIFS`, `HSTACK` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
