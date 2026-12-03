# Tỷ lệ rời bỏ và biến động thuê bao

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Mảng thuê bao sống hay chết nhờ tỷ lệ rời bỏ: mỗi tháng có bao nhiêu thuê bao rời đi.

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

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi tháng một dòng đáp án, theo thứ tự của sheet `monthly`; `month` là tham chiếu tới `monthly!A2`, `monthly!A3`…

## Yêu cầu

- `churn_rate` = `churned` ÷ `active_start` (gốc là đầu tháng).
- `net_change` = `new_customers` − `churned`.
- `customers_end` = `active_start` + `new_customers` − `churned`.

## Kết quả

Bảng đáp án (vùng A1:D13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | `month` ở cùng dòng của `monthly` |
| 2 | `churn_rate` | churned ÷ active_start, 4 chữ số thập phân |
| 3 | `net_change` | new_customers − churned |
| 4 | `customers_end` | active_start + new_customers − churned |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| month | churn_rate | net_change | customers_end |
|---|---|---|---|
| 2026-01-01 | 0.0469 | 111 | 1519 |
| 2026-02-01 | 0.0507 | 90 | 1609 |
| 2026-03-01 | 0.0447 | 115 | 1724 |
| 2026-04-01 | 0.0516 | 80 | 1804 |
| 2026-05-01 | 0.0344 | 148 | 1952 |
| 2026-06-01 | 0.042 | 14 | 1966 |
| 2026-07-01 | 0.0824 | -7 | 1959 |
| 2026-08-01 | 0.0817 | -37 | 1922 |
| 2026-09-01 | 0.0323 | 59 | 1981 |
| 2026-10-01 | 0.0772 | 21 | 2002 |
| 2026-11-01 | 0.0654 | 27 | 2029 |
| 2026-12-01 | 0.0715 | -44 | 1985 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
