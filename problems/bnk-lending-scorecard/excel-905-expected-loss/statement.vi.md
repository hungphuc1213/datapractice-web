# Expected loss = PD × LGD × EAD

> Chủ đề: **Quyết định cho vay và scorecard** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Trước khi định giá một khoản vay, ngân hàng ước lượng trung bình sẽ mất bao nhiêu. Con số đó là expected loss.

## Dữ liệu

**Sheet `loans`** — 8 khoản vay ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `loan` | văn bản | Khoản vay |
| B | `credit_limit` | số (nguyên) | Hạn mức (triệu VND) |
| C | `drawn` | số (nguyên) | Số tiền đã dùng |
| D | `pd` | số | Xác suất vỡ nợ trong 12 tháng |
| E | `collateral` | số (nguyên) | Giá thị trường của tài sản bảo đảm, 0 = không có |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `ccf` | số | Hệ số chuyển đổi: phần hạn mức chưa dùng sẽ bị rút trước khi vỡ nợ |
| B | `haircut` | số | Phần giá trị mất đi khi bán tài sản bảo đảm (0.3 = 30%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `loans` một dòng đáp án; `loan` là tham chiếu tới `loans!A2`, `loans!A3`…

## Yêu cầu

- `ead` = `drawn` + `ccf` × hạn mức chưa dùng (`credit_limit` − `drawn`).
- `lgd` = 1 − giá trị thu hồi ÷ `ead`, 4 chữ số, và không bao giờ dưới **0**.
- Giá trị thu hồi = `collateral` × (1 − `haircut`). `expected_loss` = `pd` × `lgd` (đã làm tròn) × `ead`, 2 chữ số.

## Kết quả

Bảng đáp án (vùng A1:D9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `loan` | Khoản vay |
| 2 | `ead` | dư nợ tại thời điểm vỡ nợ |
| 3 | `lgd` | tỷ lệ mất sau khi bán tài sản bảo đảm, 4 chữ số |
| 4 | `expected_loss` | PD × LGD × EAD, 2 chữ số |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| loan | ead | lgd | expected_loss |
|---|---|---|---|
| L-101 | 260 | 0.5854 | 12.18 |
| L-102 | 640 | 1 | 25.6 |
| L-103 | 460 | 1 | 69 |
| L-104 | 280 | 1 | 22.4 |
| L-105 | 300 | 1 | 7.5 |
| L-106 | 705 | 1 | 105.75 |
| L-107 | 670 | 1 | 6.7 |
| L-108 | 345 | 1 | 13.8 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MAX`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
