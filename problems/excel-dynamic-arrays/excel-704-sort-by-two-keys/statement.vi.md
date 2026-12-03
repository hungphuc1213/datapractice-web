# Sắp theo thành phố rồi theo số tiền

> Chủ đề: **Mảng động** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu. Bảng vận hành liệt kê đơn theo từng thành phố (A→Z), đơn lớn nhất đứng đầu trong mỗi thành phố. Chỉ hiển thị mã đơn và sự kiện.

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

- Khóa thứ nhất: `city`, A→Z. Thành phố **không** được hiển thị, nên dùng `SORTBY` (sắp theo một cột nằm ngoài kết quả).
- Khóa thứ hai: `amount`, **giảm dần**, trong mỗi thành phố.
- Mọi vùng khóa phủ đúng các dòng của dữ liệu: `2:21`.

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `event` | Tên sự kiện |

**Thứ tự dòng:** Các dòng là kết quả tràn ra, từ trên xuống; các dòng trống bên dưới được bỏ qua.

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | event |
|---|---|
| 40465 | Jazz Night |
| 40474 | Comedy Show |
| 40479 | Film Premiere |
| 40472 | Comedy Show |
| 40471 | Kpop Live |
| 40462 | Kpop Live |
| 40477 | Comedy Show |
| 40480 | Film Premiere |
| 40476 | Kpop Live |
| 40464 | Film Premiere |
| 40469 | Film Premiere |
| 40473 | Comedy Show |
| 40467 | Food Expo |
| 40463 | Jazz Night |
| 40468 | Comedy Show |
| 40470 | Kpop Live |
| 40466 | Film Premiere |
| 40478 | Film Premiere |
| 40475 | Jazz Night |
| 40461 | Comedy Show |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SORTBY` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
