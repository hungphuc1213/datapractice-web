# Dòng tổng hợp KPI (tình huống tổng hợp)

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Dòng tóm tắt năm cho CEO: tổng doanh thu, quý cuối, tháng tốt nhất và tỷ lệ chuyển đổi của cả năm.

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

Điền công thức vào các ô được tô màu **A2:D2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `q4_revenue` = tháng 10 tới tháng 12, dòng **11-13**.
- `best_month` = **tháng** (cột A) có doanh thu cao nhất: `INDEX(tháng, MATCH(MAX(doanh_thu), doanh_thu, 0))`.
- `year_conversion` = tổng số đơn ÷ tổng lượt truy cập (có trọng số), không phải trung bình các tỷ lệ tháng.

## Kết quả

Bảng đáp án (vùng A1:D2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_revenue` | Doanh thu 12 tháng |
| 2 | `q4_revenue` | Doanh thu tháng 10-12 (dòng 11-13) |
| 3 | `best_month` | Tháng có doanh thu cao nhất |
| 4 | `year_conversion` | Tổng số đơn ÷ tổng lượt truy cập, 4 chữ số thập phân |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_revenue | q4_revenue | best_month | year_conversion |
|---|---|---|---|
| 214295.88 | 35880.85 | 2026-01-01 | 0.0234 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INDEX`, `MATCH`, `MAX` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
