# Tăng lương công bằng theo đánh giá và khung lương

> Chủ đề: **Hiệu suất và lương thưởng** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). HR đã thống nhất một ma trận để quản lý không phải thương lượng từng người. Compa dưới 0,90 / từ 0,90 đến 1,10 / trên 1,10: **Strong** 10% / 7% / 4%, **Good** 7% / 4% / 2%, **Weak** 0%.

## Dữ liệu

**Sheet `employees`** — 9 nhân viên ở dòng 2-10

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `employee_id` | văn bản | Mã nhân viên |
| B | `level` | văn bản | Cấp bậc |
| C | `salary` | số (2 chữ số thập phân) | Lương (triệu VND) |
| D | `rating` | văn bản | Strong, Good hoặc Weak |

**Sheet `ranges`** — 3 cấp bậc ở dòng 2-4

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `level` | văn bản | Cấp bậc |
| B | `minimum` | số (nguyên) | Tối thiểu (triệu VND) |
| C | `midpoint` | số (2 chữ số thập phân) | Điểm giữa |
| D | `maximum` | số (nguyên) | Tối đa |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D10** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `employees` một dòng đáp án; `employee_id` là tham chiếu tới `employees!A2`, `employees!A3`…

## Yêu cầu

- `compa_ratio` = `salary` ÷ `midpoint` của đúng cấp bậc nhân viên, 2 chữ số.
- `raise_pct` lấy từ ma trận, dùng `compa_ratio` **đã làm tròn**. 0,90 và 1,10 thuộc cột giữa.
- `new_salary` = `salary` × (1 + `raise_pct`), 2 chữ số.

## Kết quả

Bảng đáp án (vùng A1:D10), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `employee_id` | Mã nhân viên |
| 2 | `compa_ratio` | lương ÷ midpoint của cấp bậc, 2 chữ số |
| 3 | `raise_pct` | mức tăng theo ma trận (0.07 = 7%) |
| 4 | `new_salary` | lương sau khi tăng, 2 chữ số |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| employee_id | compa_ratio | raise_pct | new_salary |
|---|---|---|---|
| E301 | 0.78 | 0.1 | 16.28 |
| E302 | 0.94 | 0.04 | 24.34 |
| E303 | 1.18 | 0 | 41.4 |
| E304 | 0.86 | 0.07 | 17.55 |
| E305 | 1.04 | 0.07 | 27.82 |
| E306 | 0.9 | 0.04 | 32.66 |
| E307 | 1.13 | 0.04 | 22.36 |
| E308 | 0.87 | 0 | 21.8 |
| E309 | 1.11 | 0.02 | 39.47 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF`, `INDEX`, `MATCH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
