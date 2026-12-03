# Bảng xếp hạng sự kiện (tình huống tổng hợp)

> Chủ đề: **Mảng động** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu. Trang chủ hiển thị bảng xếp hạng: sự kiện theo tổng doanh thu, cao nhất đứng đầu.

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

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Viết **một** công thức ở A2; nó tự tràn xuống (và sang phải). Để trống các ô còn lại: có giá trị chắn đường sẽ gây #SPILL!.

## Yêu cầu

- Mỗi sự kiện một dòng: sắp danh sách **UNIQUE**, không phải cột gốc.
- Thứ tự theo tổng doanh thu, cao nhất đứng đầu (`SORTBY(…, tổng, -1)`), không theo chữ cái.
- Sắp hai cột **cùng nhau**: `SORTBY(HSTACK(e, t), t, -1)`, để mỗi tổng luôn nằm cạnh sự kiện của nó.

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `event` | Tên sự kiện |
| 2 | `revenue` | Tổng số tiền của sự kiện |

**Thứ tự dòng:** Các dòng là kết quả tràn ra, từ trên xuống; các dòng trống bên dưới được bỏ qua.

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| event | revenue |
|---|---|
| Kpop Live | 2391.73 |
| Film Premiere | 1279.37 |
| Comedy Show | 1127.74 |
| Rock Fest | 1000.89 |
| Jazz Night | 784.62 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SORTBY`, `UNIQUE`, `SUMIFS`, `LET`, `HSTACK` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
