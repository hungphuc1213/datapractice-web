# Lập lịch trả nợ khoản vay

> Chủ đề: **Ngân hàng kiếm tiền thế nào** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Khách hỏi vì sao những kỳ đầu lại nhiều tiền lãi đến vậy. Lập lịch trả nợ là câu trả lời hiện ra ngay.

## Dữ liệu

**Sheet `loan`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `principal` | số (nguyên) | Số tiền vay (nghìn VND) |
| B | `annual_rate` | numeric(8,4) | Lãi suất năm (0.12 = 12%) |
| C | `months` | số (nguyên) | Số kỳ trả, luôn là 12 |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Dòng 2 là tháng 1. Dư nợ đầu tháng là dư nợ cuối của tháng trước.

## Yêu cầu

- Lãi suất tháng = `annual_rate` ÷ 12. `payment` của tháng 1 đến 11 = số tiền trả đều theo `PMT`, 0 chữ số, hiển thị số dương.
- `interest` = **dư nợ đầu tháng** × lãi suất tháng, 0 chữ số. `principal_paid` = `payment` − `interest`.
- Ở tháng 12, số tiền trả = dư nợ đầu tháng + lãi, để `closing_balance` đúng bằng 0.

## Kết quả

Bảng đáp án (vùng A1:E13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_no` | 1 đến 12 |
| 2 | `payment` | số tiền trả, 0 chữ số |
| 3 | `interest` | phần lãi, 0 chữ số |
| 4 | `principal_paid` | phần gốc |
| 5 | `closing_balance` | dư nợ sau khi trả |

**Thứ tự dòng:** Tháng 1 đến 12, mỗi tháng một dòng.

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| month_no | payment | interest | principal_paid | closing_balance |
|---|---|---|---|---|
| 1 | 8549 | 1140 | 7409 | 87608 |
| 2 | 8549 | 1051 | 7498 | 80110 |
| 3 | 8549 | 961 | 7588 | 72522 |
| 4 | 8549 | 870 | 7679 | 64843 |
| 5 | 8549 | 778 | 7771 | 57072 |
| 6 | 8549 | 685 | 7864 | 49208 |
| 7 | 8549 | 590 | 7959 | 41249 |
| 8 | 8549 | 495 | 8054 | 33195 |
| 9 | 8549 | 398 | 8151 | 25044 |
| 10 | 8549 | 301 | 8248 | 16796 |
| 11 | 8549 | 202 | 8347 | 8449 |
| 12 | 8550 | 101 | 8449 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `PMT`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
