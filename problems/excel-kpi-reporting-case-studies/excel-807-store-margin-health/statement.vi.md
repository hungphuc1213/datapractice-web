# Sức khỏe biên lợi nhuận theo cửa hàng

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Tài chính đánh dấu các cửa hàng có biên lợi nhuận dưới mức lành mạnh ở `settings!A2`.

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

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `target_margin` | số | Biên lợi nhuận lành mạnh của cửa hàng (0.25 = 25%) |
| B | `max_cac` | số (2 chữ số thập phân) | Chi phí tối đa chấp nhận được cho một khách mới (USD) |
| C | `min_roas` | số (2 chữ số thập phân) | Doanh thu tối thiểu chấp nhận được trên mỗi USD marketing |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi cửa hàng một dòng đáp án, theo thứ tự của sheet `stores`; `store` là tham chiếu tới `stores!A2`, `stores!A3`…

## Yêu cầu

- `margin_pct` = (`revenue` − `cost`) ÷ **`revenue`**.
- So với `settings!$A$2` (tuyệt đối).
- `"Healthy"` tính cả mức bằng mục tiêu (`>=`).

## Kết quả

Bảng đáp án (vùng A1:C9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | `store` ở cùng dòng của `stores` |
| 2 | `margin_pct` | (revenue − cost) ÷ revenue, 4 chữ số thập phân |
| 3 | `health` | "Healthy" khi margin_pct >= target_margin, ngược lại "Review" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| store | margin_pct | health |
|---|---|---|
| Old Quarter | 0.3118 | Healthy |
| West Lake | 0.375 | Healthy |
| District 1 | 0.344 | Healthy |
| Thao Dien | 0.2333 | Healthy |
| Han Market | 0.3758 | Healthy |
| My Khe | 0.3869 | Healthy |
| Ninh Kieu | 0.3333 | Healthy |
| Hue Citadel | 0.2637 | Healthy |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
