# Chiến dịch nào có lãi?

> Chủ đề: **Kênh marketing và phễu chuyển đổi** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Buổi họp tuần nhìn vào ROAS. Sản phẩm phía sau các chiến dịch có biên lãi rất khác nhau, nên cùng một ROAS có thể là lãi hoặc lỗ.

## Dữ liệu

**Sheet `campaigns`** — 6 chiến dịch ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `campaign` | văn bản | Chiến dịch |
| B | `spend` | số (nguyên) | Chi phí quảng cáo (nghìn VND) |
| C | `orders` | số (nguyên) | Số đơn |
| D | `revenue` | số (nguyên) | Doanh thu (nghìn VND) |
| E | `margin` | số | Biên lãi trước quảng cáo (0.3 = 30%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `campaigns` một dòng đáp án; `campaign` là tham chiếu tới `campaigns!A2`, `campaigns!A3`…

## Yêu cầu

- `cpa` = `spend` ÷ `orders`. Ghi `no orders` khi chưa có đơn.
- `profit` = `revenue` × `margin` − `spend`.
- `decision` = `Scale` khi lợi nhuận trên 0, bất kể ROAS.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | Chiến dịch |
| 2 | `cpa` | chi phí ÷ số đơn, 1 chữ số, hoặc `no orders` |
| 3 | `roas` | doanh thu ÷ chi phí, 2 chữ số |
| 4 | `profit` | lợi nhuận sau quảng cáo, 0 chữ số |
| 5 | `decision` | Scale hoặc Fix or stop |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| campaign | cpa | roas | profit | decision |
|---|---|---|---|---|
| Video | 169 | 2.73 | -4379 | Fix or stop |
| Search | 128 | 4.14 | 14104 | Scale |
| Influencer | 88.6 | 1.48 | -17334 | Fix or stop |
| Outlet ads | 181.8 | 11.33 | 5755 | Scale |
| Banner | no orders | 0 | -33000 | Fix or stop |
| Newsletter | 94.7 | 2.12 | -6185 | Fix or stop |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
