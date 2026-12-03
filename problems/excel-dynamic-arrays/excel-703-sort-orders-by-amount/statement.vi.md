# Sắp xếp đơn theo số tiền

> Chủ đề: **Mảng động** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu. Bộ phận tài chính xem lại các đơn từ lớn nhất tới nhỏ nhất.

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

- Sắp theo `amount`, cột thứ **5** của vùng `A:E`.
- Lớn nhất đứng đầu: thứ tự sắp **-1** (giảm dần).
- Giữ đủ 5 cột, bắt đầu bằng `order_id` (`sales!A2:E21`).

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

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | event | city | tickets | amount |
|---|---|---|---|---|
| 42521 | Food Expo | Da Nang | 8 | 646.32 |
| 42524 | Ballet Gala | HCMC | 6 | 534.54 |
| 42522 | Jazz Night | Hanoi | 6 | 447.54 |
| 42538 | Jazz Night | HCMC | 8 | 438.16 |
| 42523 | Jazz Night | Da Nang | 5 | 362.65 |
| 42536 | Food Expo | HCMC | 8 | 303.12 |
| 42530 | Food Expo | Hanoi | 3 | 251.97 |
| 42532 | Ballet Gala | Da Nang | 3 | 232.89 |
| 42529 | Kpop Live | Da Nang | 8 | 213.36 |
| 42537 | Jazz Night | Da Nang | 3 | 212.19 |
| 42525 | Ballet Gala | Hanoi | 3 | 209.04 |
| 42528 | Ballet Gala | Da Nang | 2 | 137.12 |
| 42540 | Ballet Gala | HCMC | 8 | 125.52 |
| 42534 | Ballet Gala | HCMC | 2 | 108.62 |
| 42527 | Food Expo | Hanoi | 2 | 101.34 |
| 42533 | Kpop Live | HCMC | 6 | 100.44 |
| 42531 | Jazz Night | HCMC | 2 | 93.4 |
| 42539 | Ballet Gala | Hanoi | 1 | 85.35 |
| 42535 | Jazz Night | Hanoi | 2 | 52.92 |
| 42526 | Kpop Live | Da Nang | 1 | 21.76 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SORT` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
