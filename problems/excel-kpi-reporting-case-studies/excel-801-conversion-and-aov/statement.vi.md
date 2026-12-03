# Tỷ lệ chuyển đổi và giá trị đơn trung bình

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Trang đầu của báo cáo: phễu web shop theo từng tháng.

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

Điền công thức vào các ô được tô màu **A2:C13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi tháng một dòng đáp án, theo thứ tự của sheet `monthly`; `month` là tham chiếu tới `monthly!A2`, `monthly!A3`…

## Yêu cầu

- `conversion` = `orders` ÷ `visitors` (phần khách truy cập có đặt hàng).
- `aov` (giá trị đơn trung bình) = `revenue` ÷ `orders`, 2 chữ số thập phân.
- Làm tròn `conversion` tới **4 chữ số thập phân** (hiển thị dạng phần trăm 2 chữ số).

## Kết quả

Bảng đáp án (vùng A1:C13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | `month` ở cùng dòng của `monthly` |
| 2 | `conversion` | orders ÷ visitors, 4 chữ số thập phân |
| 3 | `aov` | revenue ÷ orders, 2 chữ số thập phân |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| month | conversion | aov |
|---|---|---|
| 2026-01-01 | 0.0149 | 29.71 |
| 2026-02-01 | 0.0137 | 24.21 |
| 2026-03-01 | 0.0197 | 29.23 |
| 2026-04-01 | 0.0195 | 21.77 |
| 2026-05-01 | 0.0259 | 28.95 |
| 2026-06-01 | 0.0156 | 19.15 |
| 2026-07-01 | 0.0325 | 25.07 |
| 2026-08-01 | 0.0349 | 26.41 |
| 2026-09-01 | 0.0126 | 18.52 |
| 2026-10-01 | 0.027 | 23.19 |
| 2026-11-01 | 0.033 | 33.27 |
| 2026-12-01 | 0.0325 | 32.64 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
