# Chương trình khuyến mãi có lãi không?

> Chủ đề: **Khuyến mãi và giỏ hàng** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). "Doanh số tăng gấp đôi!" là câu mở đầu báo cáo chiến dịch. Bạn kiểm tra điều thật sự quan trọng: lợi nhuận so với khi không làm gì.

## Dữ liệu

**Sheet `promos`** — 6 chương trình ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `promo` | văn bản | Chương trình |
| B | `baseline_units` | số (nguyên) | Số lượng dự kiến nếu không khuyến mãi |
| C | `promo_units` | số (nguyên) | Số lượng bán trong khuyến mãi |
| D | `normal_price` | số (nguyên) | Giá thường (nghìn VND) |
| E | `promo_price` | số (nguyên) | Giá khuyến mãi |
| F | `unit_cost` | số (nguyên) | Giá vốn một sản phẩm |
| G | `fixed_cost` | số (nguyên) | Banner, nhân sự, setup |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `promos` một dòng đáp án; `promo` là tham chiếu tới `promos!A2`, `promos!A3`…

## Yêu cầu

- `incremental_units` = `promo_units` − `baseline_units`.
- `incremental_profit` = `promo_units` × (giá khuyến mãi − giá vốn) − `baseline_units` × (giá thường − giá vốn) − `fixed_cost`.
- `break_even_units` = (lợi nhuận baseline + `fixed_cost`) ÷ lãi mỗi sản phẩm khi khuyến mãi, làm tròn **lên**; `worth_it` = `Yes` khi `promo_units` đạt mức đó.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `promo` | Chương trình |
| 2 | `incremental_units` | số lượng bán thêm nhờ khuyến mãi |
| 3 | `incremental_profit` | lợi nhuận khi có khuyến mãi − lợi nhuận khi không có |
| 4 | `break_even_units` | số lượng nhỏ nhất để không bị lỗ |
| 5 | `worth_it` | Yes hoặc No |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| promo | incremental_units | incremental_profit | break_even_units | worth_it |
|---|---|---|---|---|
| Flash Friday | 232 | 916 | 483 | Yes |
| Buy more | 530 | 9238 | 1184 | Yes |
| Payday | 1403 | 14697 | 1474 | Yes |
| Weekend | 729 | 11107 | 804 | Yes |
| Birthday | 1642 | 91056 | 1153 | Yes |
| Clearance | 1070 | 32960 | 1354 | Yes |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUNDUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
