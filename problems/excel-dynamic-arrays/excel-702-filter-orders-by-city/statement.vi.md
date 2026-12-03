# Lọc đơn theo thành phố

> Chủ đề: **Mảng động** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu. Quản lý thành phố ở `settings!A2` muốn danh sách các đơn của mình.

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

Điền công thức vào các ô được tô màu **A2:E21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Viết **một** công thức ở A2; nó tự tràn xuống (và sang phải). Để trống các ô còn lại: có giá trị chắn đường sẽ gây #SPILL!.

## Yêu cầu

- Giữ các dòng của `sales!A2:E21` có `city` (`sales!C2:C21`, **cùng các dòng**) bằng thành phố đó.
- Thành phố lấy từ `settings!$A$2`.
- Nếu không có đơn nào khớp, hiển thị `"None"` (đối số thứ 3 của FILTER).

## Kết quả

Bảng đáp án (vùng A1:E21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `event` | Tên sự kiện |
| 3 | `city` | Thành phố |
| 4 | `tickets` | Số vé |
| 5 | `amount` | Số tiền (USD) |

**Thứ tự dòng:** Các dòng là kết quả tràn ra, từ trên xuống; các dòng trống bên dưới được bỏ qua.

## Kết quả ví dụ trên dữ liệu mẫu (11/11 dòng)

| order_id | event | city | tickets | amount |
|---|---|---|---|---|
| 41158 | Jazz Night | Hanoi | 5 | 158.9 |
| 41159 | Film Premiere | Hanoi | 6 | 122.46 |
| 41160 | Jazz Night | Hanoi | 3 | 155.52 |
| 41162 | Jazz Night | Hanoi | 2 | 167.32 |
| 41163 | Kpop Live | Hanoi | 6 | 357.3 |
| 41164 | Jazz Night | Hanoi | 8 | 384.08 |
| 41165 | Jazz Night | Hanoi | 8 | 699.2 |
| 41166 | Jazz Night | Hanoi | 3 | 107.76 |
| 41168 | Rock Fest | Hanoi | 2 | 179.02 |
| 41173 | Ballet Gala | Hanoi | 7 | 323.89 |
| 41176 | Jazz Night | Hanoi | 6 | 359.58 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `FILTER` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
