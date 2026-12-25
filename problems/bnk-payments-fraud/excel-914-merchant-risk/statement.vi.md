# Rủi ro điểm bán: chargeback và basis point

> Chủ đề: **Thanh toán và gian lận** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Tổ chức thẻ phạt ngân hàng khi điểm bán có quá nhiều khiếu nại. Mỗi tháng có hai chỉ số được kiểm tra.

## Dữ liệu

**Sheet `merchants`** — 7 nhóm ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `merchant` | văn bản | Nhóm điểm bán |
| B | `transactions` | số (nguyên) | Số giao dịch |
| C | `volume` | số (nguyên) | Giá trị giao dịch (triệu VND) |
| D | `chargebacks` | số (nguyên) | Số giao dịch khách khiếu nại đòi tiền |
| E | `fraud_amount` | số (2 chữ số thập phân) | Gian lận đã xác nhận (triệu VND) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `max_chargeback` | numeric(8,4) | Tỷ lệ chargeback tối đa (0.01 = 1%) |
| B | `max_bp` | số (nguyên) | Tỷ lệ gian lận tối đa theo basis point |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D8** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `merchants` một dòng đáp án; `merchant` là tham chiếu tới `merchants!A2`, `merchants!A3`…

## Yêu cầu

- `chargeback_rate` = `chargebacks` ÷ số `transactions`, 4 chữ số.
- `fraud_bp` = `fraud_amount` ÷ `volume` tính bằng **basis point** (1 bp = 0,01%), 1 chữ số.
- `status` = `Alert` khi **ít nhất một** chỉ số vượt giới hạn, ngược lại `OK`.

## Kết quả

Bảng đáp án (vùng A1:D8), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `merchant` | Nhóm điểm bán |
| 2 | `chargeback_rate` | chargeback ÷ số giao dịch, 4 chữ số |
| 3 | `fraud_bp` | basis point, 1 chữ số |
| 4 | `status` | Alert hoặc OK |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| merchant | chargeback_rate | fraud_bp | status |
|---|---|---|---|
| Travel | 0.005 | 15 | OK |
| Games | 0.016 | 5 | Alert |
| Fashion | 0.0011 | 15 | OK |
| Grocery | 0.0011 | 4 | OK |
| Tickets | 0.003 | 9 | OK |
| Phones | 0.002 | 45 | Alert |
| Books | 0.0051 | 9 | OK |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `OR` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
