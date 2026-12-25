# Unit economics theo kênh bán

> Chủ đề: **Bán lẻ online kiếm tiền thế nào** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Kênh có doanh thu cao nhất chưa chắc là kênh kiếm được tiền. Hãy tính một đơn hàng còn lại bao nhiêu sau mọi chi phí biến đổi.

## Dữ liệu

**Sheet `channels`** — 6 kênh ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `channel` | văn bản | Kênh bán |
| B | `orders` | số (nguyên) | Số đơn đã giao |
| C | `net_revenue` | số (nguyên) | Net revenue (nghìn VND) |
| D | `cogs` | số (nguyên) | Giá vốn hàng bán |
| E | `shipping_cost` | số (nguyên) | Phí ship Lumo Mart chịu |
| F | `payment_fee` | số (nguyên) | Phí thanh toán |
| G | `marketing_cost` | số (nguyên) | Chi phí marketing của kênh |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `target_margin` | số | Contribution margin mục tiêu (0.15 = 15%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `channels` một dòng đáp án; `channel` là tham chiếu tới `channels!A2`, `channels!A3`…

## Yêu cầu

- `cm_per_order` = (net revenue − giá vốn − ship − phí thanh toán − **marketing**) ÷ `orders`, 2 chữ số.
- `cm_pct` = cùng contribution margin đó ÷ `net_revenue`, 4 chữ số.
- `verdict`: `Losing` khi `cm_per_order` < 0, `Healthy` khi `cm_pct` ≥ `target_margin`, còn lại `Thin`.

## Kết quả

Bảng đáp án (vùng A1:D7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `cm_per_order` | contribution margin mỗi đơn, 2 chữ số |
| 3 | `cm_pct` | contribution margin ÷ net revenue, 4 chữ số |
| 4 | `verdict` | Losing, Thin hoặc Healthy |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| channel | cm_per_order | cm_pct | verdict |
|---|---|---|---|
| App | -3.9 | -0.0142 | Losing |
| Website | 13.12 | 0.0432 | Thin |
| Social shop | 30.32 | 0.0758 | Thin |
| Partner site | 11.33 | 0.0285 | Thin |
| Store pickup | -15.58 | -0.0487 | Losing |
| Corporate | 13.43 | 0.0605 | Thin |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
