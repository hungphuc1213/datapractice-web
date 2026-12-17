# Tỷ lệ hoàn thành chỉ tiêu theo cửa hàng

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Quản lý cửa hàng được đánh giá theo chỉ tiêu năm.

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

- `attainment` = `revenue` ÷ `target` (1 = 100%).
- `"On target"` từ **100%** trở lên (`>= 1`).
- `"Close"` từ **90%** trở lên (`>= 0.9`), còn lại `"Behind"`.

## Kết quả

Bảng đáp án (vùng A1:C9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | `store` ở cùng dòng của `stores` |
| 2 | `attainment` | revenue ÷ target, 4 chữ số thập phân |
| 3 | `status` | "On target" (>= 100%), "Close" (>= 90%) hoặc "Behind" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| store | attainment | status |
|---|---|---|
| Old Quarter | 0.8983 | Behind |
| West Lake | 0.9222 | Close |
| District 1 | 1.0049 | On target |
| Thao Dien | 1.1742 | On target |
| Han Market | 0.8683 | Behind |
| My Khe | 0.9598 | Close |
| Ninh Kieu | 1.0685 | On target |
| Hue Citadel | 1.1302 | On target |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
