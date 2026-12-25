# Báo cáo eNPS giữ đúng lời hứa

> Chủ đề: **Gắn kết và nghỉ việc** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Khảo sát được thông báo là ẩn danh. Báo cáo sẽ gửi tới mọi quản lý.

## Dữ liệu

**Sheet `survey`** — 6 team ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `team` | văn bản | Team |
| B | `employees` | số (nguyên) | Số nhân viên được mời |
| C | `promoters` | số (nguyên) | Điểm 9 và 10 |
| D | `passives` | số (nguyên) | Điểm 7 và 8 |
| E | `detractors` | số (nguyên) | Điểm 0 đến 6 |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `min_answers` | số (nguyên) | Số câu trả lời tối thiểu để công bố điểm |
| B | `min_response` | số | Tỷ lệ phản hồi thấp nhất chấp nhận được |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `survey` một dòng đáp án; `team` là tham chiếu tới `survey!A2`, `survey!A3`…

## Yêu cầu

- `enps` = (promoters − detractors) ÷ **toàn bộ** câu trả lời × 100, 1 chữ số.
- Ghi `hidden` khi team có ít hơn `min_answers` câu trả lời.
- `comment`: bị ẩn → `Too few answers`; tỷ lệ phản hồi dưới `min_response` → `Low response`; còn lại `OK`.

## Kết quả

Bảng đáp án (vùng A1:D7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `team` | Team |
| 2 | `response_rate` | số câu trả lời ÷ số nhân viên, 4 chữ số |
| 3 | `enps` | eNPS 1 chữ số, hoặc `hidden` |
| 4 | `comment` | Too few answers, Low response hoặc OK |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| team | response_rate | enps | comment |
|---|---|---|---|
| Backend | 0.7 | -14.3 | OK |
| Design | 0.8889 | 87.5 | OK |
| Finance | 0.4375 | 42.9 | Low response |
| Legal | 0.3333 | hidden | Too few answers |
| Sales | 0.8 | 53.1 | OK |
| Support | 0.375 | 33.3 | Low response |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `SUM` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
