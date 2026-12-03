# Xếp hạng cửa hàng

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Bảng xếp hạng cửa hàng được trình chiếu ở cuộc họp tháng.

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

- Hạng 1 = doanh thu **cao nhất**: `RANK.EQ(giá_trị, vùng, 0)`.
- Vùng xếp hạng là **tuyệt đối** (`stores!$C$2:$C$9`): mỗi cửa hàng được xếp trong cả 8 cửa hàng.
- `league` = "Top 3" cho hạng **1 tới 3**.

## Kết quả

Bảng đáp án (vùng A1:C9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | `store` ở cùng dòng của `stores` |
| 2 | `rank` | 1 = doanh thu cao nhất |
| 3 | `league` | "Top 3" cho hạng 1-3, còn lại "Others" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| store | rank | league |
|---|---|---|
| Old Quarter | 5 | Others |
| West Lake | 3 | Top 3 |
| District 1 | 1 | Top 3 |
| Thao Dien | 8 | Others |
| Han Market | 6 | Others |
| My Khe | 2 | Top 3 |
| Ninh Kieu | 4 | Others |
| Hue Citadel | 7 | Others |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `RANK.EQ` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
