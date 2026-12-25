# Voucher thật sự tạo thêm được gì?

> Chủ đề: **Attribution và incrementality** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Mỗi chiến dịch giữ lại một nhóm ngẫu nhiên không nhận voucher. Nhờ vậy bạn tính được voucher tạo thêm bao nhiêu và có bù nổi chi phí không.

## Dữ liệu

**Sheet `campaigns`** — 6 chiến dịch ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `campaign` | văn bản | Chiến dịch |
| B | `reached` | số (nguyên) | Số khách được tiếp cận |
| C | `buyers` | số (nguyên) | Số người mua trong đó |
| D | `holdout` | số (nguyên) | Số khách trong nhóm holdout ngẫu nhiên |
| E | `holdout_buyers` | số (nguyên) | Số người mua trong holdout |
| F | `cost` | số (nguyên) | Chi phí chiến dịch (nghìn VND) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `margin_per_order` | số (nguyên) | Lãi đóng góp mỗi đơn (nghìn VND) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `campaigns` một dòng đáp án; `campaign` là tham chiếu tới `campaigns!A2`, `campaigns!A3`…

## Yêu cầu

- `incremental_orders` = `buyers` − `reached` × tỷ lệ của holdout, 0 chữ số.
- `cost_per_incremental` chia cho số đơn **tạo thêm**. Ghi `no effect` khi không có.
- `result` = số đơn tạo thêm × `margin_per_order` − `cost`.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | Chiến dịch |
| 2 | `lift_points` | chênh lệch hai tỷ lệ theo điểm phần trăm, 2 chữ số |
| 3 | `incremental_orders` | số đơn tạo thêm, 0 chữ số |
| 4 | `cost_per_incremental` | chi phí ÷ số đơn tạo thêm, 1 chữ số, hoặc `no effect` |
| 5 | `result` | số đơn tạo thêm × lãi − chi phí |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| campaign | lift_points | incremental_orders | cost_per_incremental | result |
|---|---|---|---|---|
| Birthday voucher | 0.27 | 20 | 150 | -1200 |
| Free shipping | 1.98 | 152 | 65.8 | 3680 |
| Win-back mail | 1.19 | 94 | 148.9 | -5540 |
| Flash sale | 2.99 | 182 | 104.4 | -2620 |
| New arrival | -0.42 | -24 | no effect | -12160 |
| Loyalty points | 0.59 | 13 | 307.7 | -2830 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
