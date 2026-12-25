# Độ co giãn của cầu theo giá

> Chủ đề: **Khuyến mãi và giỏ hàng** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Sáu sản phẩm vừa được thử giá mới. Nếu khách phản ứng mạnh, giảm giá sẽ tăng doanh thu. Nếu không, khoản giảm giá chỉ là quà tặng.

## Dữ liệu

**Sheet `tests`** — 6 sản phẩm ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product` | văn bản | Sản phẩm |
| B | `old_price` | số (nguyên) | Giá trước thử nghiệm (nghìn VND) |
| C | `new_price` | số (nguyên) | Giá khi thử nghiệm |
| D | `old_units` | số (nguyên) | Số bán trước |
| E | `new_units` | số (nguyên) | Số bán khi thử |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `tests` một dòng đáp án; `product` là tham chiếu tới `tests!A2`, `tests!A3`…

## Yêu cầu

- Mức thay đổi tính theo **điểm giữa**: (mới − cũ) ÷ trung bình của cũ và mới, 4 chữ số.
- `elasticity` = `units_change` ÷ `price_change` (số đã làm tròn), 2 chữ số.
- `verdict` = `Elastic` khi **độ lớn** của elasticity trên 1, ngược lại `Inelastic`.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `price_change` | thay đổi ÷ điểm giữa, 4 chữ số |
| 3 | `units_change` | thay đổi ÷ điểm giữa, 4 chữ số |
| 4 | `elasticity` | thay đổi số lượng ÷ thay đổi giá, 2 chữ số |
| 5 | `verdict` | Elastic hoặc Inelastic |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| product | price_change | units_change | elasticity | verdict |
|---|---|---|---|---|
| Rice | -0.2661 | 0.0997 | -0.37 | Inelastic |
| Shampoo | -0.1654 | 0.2253 | -1.36 | Elastic |
| Chocolate | -0.1261 | 0.2225 | -1.76 | Elastic |
| Detergent | -0.2963 | 0.1818 | -0.61 | Inelastic |
| Perfume | -0.1538 | 0.2692 | -1.75 | Elastic |
| Batteries | -0.1647 | 0.0711 | -0.43 | Inelastic |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `ABS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
