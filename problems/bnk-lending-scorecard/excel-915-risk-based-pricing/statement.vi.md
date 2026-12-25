# Định giá theo rủi ro và khả năng trả nợ

> Chủ đề: **Quyết định cho vay và scorecard** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Một mức lãi suất cho tất cả nghĩa là khách tốt trả thay khách xấu. Ngân hàng định giá từng khoản vay theo rủi ro, rồi kiểm tra khách có trả nổi không.

## Dữ liệu

**Sheet `applicants`** — 8 khách ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `customer` | văn bản | Khách hàng (hư cấu) |
| B | `income` | số (nguyên) | Thu nhập tháng (triệu VND) |
| C | `existing_debt` | số (2 chữ số thập phân) | Tiền trả hằng tháng cho các khoản vay khác |
| D | `new_payment` | số (2 chữ số thập phân) | Tiền trả hằng tháng của khoản vay mới |
| E | `pd` | numeric(8,4) | Xác suất vỡ nợ trong một năm |
| F | `lgd` | numeric(8,4) | Tỷ lệ mất khi vỡ nợ |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `cost_of_funds` | numeric(8,4) | Lãi trả cho tiền gửi |
| B | `operating_cost` | numeric(8,4) | Chi phí vận hành |
| C | `profit_margin` | numeric(8,4) | Biên lợi nhuận mục tiêu |
| D | `max_dti` | numeric(8,4) | Tỷ lệ nợ trên thu nhập tối đa |
| E | `rate_cap` | numeric(8,4) | Lãi suất cao nhất ngân hàng chấp nhận chào |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `applicants` một dòng đáp án; `customer` là tham chiếu tới `applicants!A2`, `applicants!A3`…

## Yêu cầu

- `minimum_rate` = chi phí vốn + chi phí vận hành + biên lợi nhuận + expected loss (`pd` × `lgd`), 4 chữ số.
- `dti` = **mọi** khoản trả nợ hằng tháng, cũ và mới, ÷ `income`, 4 chữ số.
- `decision` = `Decline` khi `dti` vượt `max_dti` **hoặc** `minimum_rate` vượt `rate_cap`, ngược lại `Offer`.

## Kết quả

Bảng đáp án (vùng A1:D9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer` | Khách hàng |
| 2 | `minimum_rate` | lãi suất năm, 4 chữ số |
| 3 | `dti` | tỷ lệ nợ trên thu nhập, 4 chữ số |
| 4 | `decision` | Offer hoặc Decline |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| customer | minimum_rate | dti | decision |
|---|---|---|---|
| An | 0.093 | 0.1167 | Offer |
| Binh | 0.093 | 0.2 | Offer |
| Chi | 0.093 | 0.549 | Decline |
| Dung | 0.09 | 0.2 | Offer |
| Giang | 0.111 | 0.3405 | Offer |
| Hoa | 0.177 | 0.1486 | Decline |
| Khanh | 0.09 | 0.22 | Offer |
| Lan | 0.105 | 0.2385 | Offer |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `OR` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
