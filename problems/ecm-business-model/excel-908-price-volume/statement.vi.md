# Do giá hay do số lượng?

> Chủ đề: **Bán lẻ online kiếm tiền thế nào** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Doanh thu thay đổi. Category manager hỏi câu quen thuộc: ta bán được nhiều hơn, hay chỉ là đổi giá?

## Dữ liệu

**Sheet `sales`** — 6 sản phẩm ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product` | văn bản | Sản phẩm |
| B | `price_before` | số (nguyên) | Giá tháng trước (nghìn VND) |
| C | `units_before` | số (nguyên) | Số bán tháng trước |
| D | `price_after` | số (nguyên) | Giá tháng này |
| E | `units_after` | số (nguyên) | Số bán tháng này |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `sales` một dòng đáp án; `product` là tham chiếu tới `sales!A2`, `sales!A3`…

## Yêu cầu

- `volume_effect` = thay đổi số lượng × giá **cũ**.
- `price_effect` = thay đổi giá × số lượng **mới**. Hai phần cộng lại bằng `revenue_change`.
- `main_driver` = phần có độ lớn cao hơn, bất kể dấu.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `revenue_change` | doanh thu tháng này − tháng trước |
| 3 | `volume_effect` | phần do số lượng |
| 4 | `price_effect` | phần do giá |
| 5 | `main_driver` | Price hoặc Volume |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| product | revenue_change | volume_effect | price_effect | main_driver |
|---|---|---|---|---|
| Coffee | 7455 | 3120 | 4335 | Price |
| Tea | 22168 | 7930 | 14238 | Price |
| Snacks | -3080 | -3450 | 370 | Volume |
| Milk | -4890 | -3450 | -1440 | Volume |
| Juice | 25650 | 11160 | 14490 | Price |
| Noodles | -6444 | -2640 | -3804 | Price |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ABS`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
