# Scorecard đánh giá seller

> Chủ đề: **Hoàn trả và chất lượng seller** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Khi seller gửi trễ, khách sẽ trách Lumo Mart. Team marketplace áp dụng cùng ba quy tắc cho mọi seller.

## Dữ liệu

**Sheet `sellers`** — 8 seller ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `seller` | văn bản | Người bán |
| B | `orders` | số (nguyên) | Số đơn nhận |
| C | `cancelled` | số (nguyên) | Số đơn seller tự hủy |
| D | `late` | số (nguyên) | Số đơn gửi trễ |
| E | `rating` | số | Điểm đánh giá trung bình, 1 đến 5 |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `max_late` | số | Tỷ lệ gửi trễ tối đa cho phép |
| B | `max_cancel` | số | Tỷ lệ hủy tối đa cho phép |
| C | `min_rating` | số | Điểm đánh giá tối thiểu cho phép |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `sellers` một dòng đáp án; `seller` là tham chiếu tới `sellers!A2`, `sellers!A3`…

## Yêu cầu

- `late_rate` = `late` ÷ số đơn **thật sự đã gửi** (`orders` − `cancelled`); `cancel_rate` = `cancelled` ÷ `orders`; 4 chữ số.
- `breaches` đếm số quy tắc vi phạm: tỷ lệ trễ **vượt** `max_late`, tỷ lệ hủy **vượt** `max_cancel`, rating **dưới** `min_rating`. Đúng bằng giới hạn thì vẫn đạt.
- Mọi giới hạn lấy từ `settings`, cùng một dòng cho mọi seller. `action`: 0 → `Keep`, 1 → `Coach`, 2 hoặc 3 → `Suspend ads`.

## Kết quả

Bảng đáp án (vùng A1:E9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `seller` | Người bán |
| 2 | `late_rate` | gửi trễ ÷ số đơn đã gửi, 4 chữ số |
| 3 | `cancel_rate` | đơn hủy ÷ tổng đơn, 4 chữ số |
| 4 | `breaches` | số quy tắc vi phạm, 0 đến 3 |
| 5 | `action` | Keep, Coach hoặc Suspend ads |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| seller | late_rate | cancel_rate | breaches | action |
|---|---|---|---|---|
| Seller A | 0.0081 | 0.0289 | 1 | Coach |
| Seller B | 0.0395 | 0.0484 | 1 | Coach |
| Seller C | 0.029 | 0.0282 | 2 | Suspend ads |
| Seller D | 0.0781 | 0.0486 | 2 | Suspend ads |
| Seller E | 0.0288 | 0.0291 | 1 | Coach |
| Seller F | 0.0295 | 0.03 | 2 | Suspend ads |
| Seller G | 0.079 | 0.0495 | 3 | Suspend ads |
| Seller H | 0.0099 | 0.0289 | 1 | Coach |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
