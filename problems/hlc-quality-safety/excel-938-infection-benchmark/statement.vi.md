# Nhiễm khuẩn so với mức tham chiếu

> Chủ đề: **Chất lượng và an toàn người bệnh** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Tổ kiểm soát nhiễm khuẩn tháng này đi được hai khoa. Con số thô lúc nào cũng chỉ vào khoa hồi sức, nên hãy so mỗi khoa với các khoa cùng loại.

## Dữ liệu

**Sheet `wards`** — 6 khoa ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `ward` | văn bản | Khoa |
| B | `patient_days` | số (nguyên) | Số ngày điều trị trong năm |
| C | `infections` | số (nguyên) | Số ca nhiễm khuẩn bệnh viện |
| D | `benchmark` | numeric(8,4) | Số ca thông thường trên 1.000 ngày điều trị ở loại khoa này |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `wards` một dòng đáp án; `ward` là tham chiếu tới `wards!A2`, `wards!A3`…

## Yêu cầu

- `rate_per_1000` = số ca / số ngày điều trị × 1.000.
- `avoidable` = thực tế − dự kiến, nhưng không nhỏ hơn 0.
- `reading`: dưới 3 ca dự kiến (giá trị đã làm tròn) → `Too few cases`; tỷ số trên 1.25 → `Investigate`; dưới 0.75 → `Learn from this ward`; còn lại `As expected`.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ward` | Khoa |
| 2 | `rate_per_1000` | số ca trên 1.000 ngày điều trị, 2 chữ số |
| 3 | `expected` | số ca dự kiến, 1 chữ số |
| 4 | `ratio` | thực tế ÷ dự kiến (chưa làm tròn), 2 chữ số |
| 5 | `avoidable` | số ca vượt mức dự kiến, không âm, 1 chữ số |
| 6 | `reading` | `Too few cases`, `Investigate`, `Learn from this ward` hoặc `As expected` |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| ward | rate_per_1000 | expected | ratio | avoidable | reading |
|---|---|---|---|---|---|
| ICU | 3.49 | 9.2 | 0.87 | 0 | As expected |
| Internal | 2.38 | 6.9 | 1.58 | 4.1 | Investigate |
| Maternity | 0 | 0.3 | 0 | 0 | Too few cases |
| Surgery | 1.88 | 5.3 | 0.94 | 0 | As expected |
| Urology | 3.93 | 1 | 1.96 | 1 | Too few cases |
| Neurology | 0.99 | 3.6 | 0.55 | 0 | Learn from this ward |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
