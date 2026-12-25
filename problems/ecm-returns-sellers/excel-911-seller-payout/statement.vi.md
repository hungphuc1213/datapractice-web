# Bảng thanh toán hằng tuần cho seller

> Chủ đề: **Hoàn trả và chất lượng seller** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Mỗi thứ Hai, sàn thanh toán cho seller. Một công thức sai là hàng trăm tin nhắn giận dữ.

## Dữ liệu

**Sheet `sellers`** — 7 seller ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `seller` | văn bản | Người bán |
| B | `gmv` | số (nguyên) | Giá trị đã giao (nghìn VND) |
| C | `refunds` | số (nguyên) | Hoàn tiền trong tuần |
| D | `commission_rate` | numeric(8,4) | Hoa hồng (0.08 = 8%) |
| E | `late_orders` | số (nguyên) | Số đơn gửi trễ |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `fee_per_late` | số (nguyên) | Phí mỗi đơn trễ |
| B | `fee_cap` | số (nguyên) | Mức phí trễ tối đa mỗi tuần |
| C | `min_payout` | số (nguyên) | Số tiền tối thiểu để chuyển khoản |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E8** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `sellers` một dòng đáp án; `seller` là tham chiếu tới `sellers!A2`, `sellers!A3`…

## Yêu cầu

- `commission` = (`gmv` − `refunds`) × `commission_rate`, 0 chữ số.
- `late_fee` = `late_orders` × `fee_per_late`, tối đa bằng `fee_cap`.
- `payout` = `gmv` − `refunds` − `commission` − `late_fee`. `status` = `Pay` khi đạt `min_payout`, ngược lại `Hold` (chuyển sang tuần sau).

## Kết quả

Bảng đáp án (vùng A1:E8), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `seller` | Người bán |
| 2 | `commission` | 0 chữ số |
| 3 | `late_fee` | phí đã áp mức trần |
| 4 | `payout` | số tiền phải trả seller |
| 5 | `status` | Pay hoặc Hold |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| seller | commission | late_fee | payout | status |
|---|---|---|---|---|
| Seller A | 174 | 100 | 1902 | Pay |
| Seller B | 706 | 0 | 5176 | Pay |
| Seller C | 422 | 150 | 2943 | Pay |
| Seller D | 22 | 50 | 108 | Hold |
| Seller E | 585 | 50 | 4237 | Pay |
| Seller F | 526 | 150 | 5894 | Pay |
| Seller G | 459 | 0 | 5281 | Pay |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MIN`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
