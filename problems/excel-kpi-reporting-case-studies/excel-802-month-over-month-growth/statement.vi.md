# Tăng trưởng so với tháng trước

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Web shop có đang tăng trưởng không? So mỗi tháng với tháng liền trước.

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

Điền công thức vào các ô được tô màu **A2:B12** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi tháng một dòng đáp án **từ tháng 2** (tháng 1 không có tháng trước): dòng 2 của Answer = dòng 3 của `monthly` (tháng 2), cứ thế tiếp.

## Yêu cầu

- Tăng trưởng = tháng hiện tại ÷ **tháng trước** − 1 (gốc so sánh là tháng trước).
- Tháng trước là **dòng ngay trên** (tham chiếu tương đối), không phải một tháng cố định.
- Làm tròn **4 chữ số thập phân**.

## Kết quả

Bảng đáp án (vùng A1:B12), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng 2 tới 12 (`monthly!A3`…) |
| 2 | `mom_growth` | revenue ÷ doanh thu tháng trước − 1, 4 chữ số thập phân |

**Thứ tự dòng:** Tháng 2 tới tháng 12.

## Kết quả ví dụ trên dữ liệu mẫu (11/11 dòng)

| month | mom_growth |
|---|---|
| 2026-02-01 | 0.3774 |
| 2026-03-01 | 1.5938 |
| 2026-04-01 | -0.3434 |
| 2026-05-01 | -0.3242 |
| 2026-06-01 | 1.2396 |
| 2026-07-01 | -0.0829 |
| 2026-08-01 | 0.2765 |
| 2026-09-01 | -0.7762 |
| 2026-10-01 | 4.4779 |
| 2026-11-01 | -0.8202 |
| 2026-12-01 | 0.8753 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
