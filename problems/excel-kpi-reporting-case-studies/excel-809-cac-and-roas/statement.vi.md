# CAC, ROAS và quyết định mở rộng

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Marketing xin tăng ngân sách. Quy tắc: chỉ mở rộng ở những tháng chi phí thu hút đủ thấp **và** hiệu quả đủ cao.

## Dữ liệu

**Sheet `monthly`** — 12 tháng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `month` | ngày | Ngày đầu tháng (2026) |
| B | `visitors` | số (nguyên) | Lượt truy cập web shop |
| C | `orders` | số (nguyên) | Số đơn web shop |
| D | `revenue` | số (2 chữ số thập phân) | Doanh thu web shop (USD) |
| E | `marketing_cost` | số (2 chữ số thập phân) | Chi phí marketing online (USD) |
| F | `new_customers` | số (nguyên) | Số thuê bao mới |
| G | `active_start` | số (nguyên) | Số thuê bao đầu tháng |
| H | `churned` | số (nguyên) | Số thuê bao hủy trong tháng |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `target_margin` | số | Biên lợi nhuận lành mạnh của cửa hàng (0.25 = 25%) |
| B | `max_cac` | số (2 chữ số thập phân) | Chi phí tối đa chấp nhận được cho một khách mới (USD) |
| C | `min_roas` | số (2 chữ số thập phân) | Doanh thu tối thiểu chấp nhận được trên mỗi USD marketing |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi tháng một dòng đáp án, theo thứ tự của sheet `monthly`; `month` là tham chiếu tới `monthly!A2`, `monthly!A3`…

## Yêu cầu

- `cac` (chi phí thu hút khách) = `marketing_cost` ÷ **`new_customers`**.
- `roas` (doanh thu trên chi phí quảng cáo) = `revenue` ÷ `marketing_cost`.
- `"Scale"` chỉ khi **cả hai**: `cac` <= `settings!$B$2` **và** `roas` >= `settings!$C$2`.

## Kết quả

Bảng đáp án (vùng A1:D13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | `month` ở cùng dòng của `monthly` |
| 2 | `cac` | marketing_cost ÷ new_customers, 2 chữ số thập phân |
| 3 | `roas` | revenue ÷ marketing_cost, 2 chữ số thập phân |
| 4 | `decision` | "Scale" khi CAC <= max_cac VÀ ROAS >= min_roas, ngược lại "Fix" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| month | cac | roas | decision |
|---|---|---|---|
| 2026-01-01 | 71.73 | 3.38 | Fix |
| 2026-02-01 | 14.47 | 5.03 | Scale |
| 2026-03-01 | 27.02 | 6.23 | Scale |
| 2026-04-01 | 55.49 | 3.59 | Fix |
| 2026-05-01 | 50.79 | 2.22 | Fix |
| 2026-06-01 | 26.62 | 3.49 | Scale |
| 2026-07-01 | 49.7 | 1.26 | Fix |
| 2026-08-01 | 93 | 1.29 | Fix |
| 2026-09-01 | 18.67 | 4.47 | Scale |
| 2026-10-01 | 58.84 | 1.37 | Fix |
| 2026-11-01 | 41.66 | 2.26 | Fix |
| 2026-12-01 | 27.83 | 1.93 | Fix |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `AND`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
