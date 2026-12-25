# Pareto: theo số lần và theo chi phí

> Chủ đề: **Chất lượng và SPC** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Lỗi thường gặp nhất là vết xước, đánh bóng một phút là xong. Lỗi đắt nhất chỉ xảy ra vài lần mỗi tháng. Hãy cho thấy cả hai góc nhìn.

## Dữ liệu

**Sheet `defects`** — 7 loại lỗi ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `defect` | văn bản | Loại lỗi (đã xếp theo số lần, lớn nhất trước) |
| B | `cases` | số (nguyên) | Số lần |
| C | `cost_per_case` | số (nguyên) | Chi phí mỗi lần (nghìn VND) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E8** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `defects` một dòng đáp án; `defect` là tham chiếu tới `defects!A2`, `defects!A3`…

## Yêu cầu

- `cumulative_share` = số lần từ dòng đầu đến dòng này ÷ tổng số lần.
- `priority` = `Focus` khi tỷ trọng **trước** dòng đó còn dưới 0,8, ngược lại `Later`.
- `cost_rank` xếp hạng theo `cost`, 1 = cao nhất.

## Kết quả

Bảng đáp án (vùng A1:E8), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `defect` | Loại lỗi |
| 2 | `cumulative_share` | tỷ trọng cộng dồn trên tổng số lần, 4 chữ số |
| 3 | `priority` | Focus hoặc Later |
| 4 | `cost` | số lần × chi phí mỗi lần |
| 5 | `cost_rank` | 1 = tốn nhất |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| defect | cumulative_share | priority | cost | cost_rank |
|---|---|---|---|---|
| Scratched paint | 0.4136 | Focus | 1580 | 5 |
| Loose bolt | 0.6335 | Focus | 2100 | 3 |
| Crooked wheel | 0.822 | Focus | 2160 | 2 |
| Wrong label | 0.9162 | Later | 180 | 7 |
| Bent rim | 0.9634 | Later | 2700 | 1 |
| Dirty chain | 0.9895 | Later | 200 | 6 |
| Cracked frame | 1 | Later | 1800 | 4 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUM`, `RANK` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
