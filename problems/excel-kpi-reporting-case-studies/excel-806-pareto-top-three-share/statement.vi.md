# Pareto: tỷ trọng của 3 cửa hàng lớn nhất

> Chủ đề: **Báo cáo KPI & tình huống kinh doanh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó. Doanh thu cửa hàng tập trung tới mức nào? Hội đồng muốn biết tỷ trọng của ba cửa hàng lớn nhất.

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

Điền công thức vào các ô được tô màu **A2:C2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `top3_revenue` = **ba doanh thu lớn nhất** (`LARGE(vùng, k)` với k = 1, 2, 3), dù chúng nằm ở đâu trong danh sách.
- `top3_share` = `top3_revenue` ÷ `total_revenue`.
- Làm tròn tỷ trọng tới **4 chữ số thập phân**.

## Kết quả

Bảng đáp án (vùng A1:C2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `top3_revenue` | Doanh thu của 3 cửa hàng lớn nhất |
| 2 | `total_revenue` | Doanh thu của mọi cửa hàng |
| 3 | `top3_share` | top3_revenue ÷ total_revenue, 4 chữ số thập phân |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| top3_revenue | total_revenue | top3_share |
|---|---|---|
| 493000 | 1084000 | 0.4548 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `LARGE` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
