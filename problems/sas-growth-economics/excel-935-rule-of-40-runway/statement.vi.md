# Rule of 40 và runway

> Chủ đề: **Hiệu quả tăng trưởng và định giá** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Ban điều hành so Nodara với năm đối thủ (cũng hư cấu). Tăng trưởng nhanh có thể bù cho việc lỗ, nhưng chỉ khi trong ngân hàng còn tiền.

## Dữ liệu

**Sheet `companies`** — 6 công ty ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `company` | văn bản | Công ty |
| B | `revenue_2024` | số (nguyên) | Doanh thu 2024 (triệu VND) |
| C | `revenue_2025` | số (nguyên) | Doanh thu 2025 (triệu VND) |
| D | `operating_result` | số (nguyên) | Kết quả hoạt động 2025, âm = lỗ (triệu VND) |
| E | `cash` | số (nguyên) | Tiền mặt cuối 2025 (triệu VND) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `companies` một dòng đáp án; `company` là tham chiếu tới `companies!A2`, `companies!A3`…

## Yêu cầu

- `growth_pct` và `margin_pct` lấy 1 chữ số. Biên lợi nhuận dùng doanh thu 2025. `rule_of_40` cộng hai tỷ lệ **chưa làm tròn** rồi mới làm tròn.
- `runway_months` = tiền mặt / mức lỗ mỗi tháng, làm tròn **xuống** thành số tháng trọn vẹn. Ghi `profitable` khi kết quả không âm.
- `comment`: rule of 40 từ 40 trở lên → `Strong`; nếu không, runway dưới 12 tháng → `Raise money or cut cost`; còn lại `Improve`.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `company` | Công ty |
| 2 | `growth_pct` | tăng trưởng doanh thu theo %, 1 chữ số |
| 3 | `margin_pct` | kết quả hoạt động ÷ doanh thu 2025 theo %, 1 chữ số |
| 4 | `rule_of_40` | tăng trưởng + biên lợi nhuận theo %, 1 chữ số |
| 5 | `runway_months` | số tháng trọn vẹn tiền còn đủ dùng, hoặc `profitable` |
| 6 | `comment` | `Strong`, `Raise money or cut cost` hoặc `Improve` |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| company | growth_pct | margin_pct | rule_of_40 | runway_months | comment |
|---|---|---|---|---|---|
| Nodara | 54.7 | -10 | 44.7 | 158 | Strong |
| Taskly | 12.9 | 32 | 44.9 | profitable | Strong |
| Bluedesk | 81.4 | -60 | 21.4 | 5 | Raise money or cut cost |
| Formia | 26.1 | 18 | 44.1 | profitable | Strong |
| Kanbo | 7.7 | 5 | 12.7 | profitable | Improve |
| Orvi | 42.2 | -35 | 7.2 | 26 | Improve |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `ROUND`, `ROUNDDOWN` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
