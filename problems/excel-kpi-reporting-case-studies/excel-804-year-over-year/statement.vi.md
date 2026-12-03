# Chênh lệch và tăng trưởng so với năm trước

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Hội đồng quản trị so sánh mỗi cửa hàng với năm ngoái. Cửa hàng mới mở năm nay không có doanh thu năm ngoái.

## Dữ liệu

**Sheet `stores`** — 8 cửa hàng ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `store` | văn bản | Tên cửa hàng |
| B | `region` | văn bản | North, Central hoặc South |
| C | `revenue` | số (2 chữ số thập phân) | Doanh thu năm nay (USD) |
| D | `target` | số (2 chữ số thập phân) | Chỉ tiêu doanh thu năm nay (USD) |
| E | `cost` | số (2 chữ số thập phân) | Chi phí vận hành năm nay (USD) |
| F | `last_year_revenue` | số (2 chữ số thập phân) | Doanh thu năm ngoái (trống = cửa hàng mới mở năm nay) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi cửa hàng một dòng đáp án, theo thứ tự của sheet `stores`; `store` là tham chiếu tới `stores!A2`, `stores!A3`…

## Yêu cầu

- `variance` = `revenue` − `last_year_revenue` (dương = tăng trưởng).
- `yoy` = `revenue` ÷ `last_year_revenue` − 1: gốc so sánh là **năm ngoái**.
- Cửa hàng không có doanh thu năm ngoái hiện `"New"` (`IFERROR`).

## Kết quả

Bảng đáp án (vùng A1:C9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | `store` ở cùng dòng của `stores` |
| 2 | `variance` | revenue − last_year_revenue (năm ngoái trống tính là 0) |
| 3 | `yoy` | revenue ÷ last_year_revenue − 1, 4 chữ số thập phân; "New" với cửa hàng không có năm ngoái |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| store | variance | yoy |
|---|---|---|
| Old Quarter | -14300 | -0.0624 |
| West Lake | 30800 | 0.1392 |
| District 1 | -31600 | -0.1122 |
| Thao Dien | 28500 | 0.1316 |
| Han Market | 18900 | 0.1642 |
| My Khe | -18200 | -0.1196 |
| Ninh Kieu | 12300 | 0.1111 |
| Hue Citadel | -11400 | -0.0971 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IFERROR`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
