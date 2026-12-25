# A/B test: tác động thật hay may mắn?

> Chủ đề: **Thử nghiệm marketing** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Sáu thử nghiệm kết thúc tuần trước. Ở năm thử nghiệm, B có tỷ lệ cao hơn. Bao nhiêu chiến thắng trong số đó là thật?

## Dữ liệu

**Sheet `tests`** — 6 thử nghiệm ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `experiment` | văn bản | Thử nghiệm |
| B | `visitors_a` | số (nguyên) | Số khách ở A |
| C | `buyers_a` | số (nguyên) | Số người mua ở A |
| D | `visitors_b` | số (nguyên) | Số khách ở B |
| E | `buyers_b` | số (nguyên) | Số người mua ở B |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `tests` một dòng đáp án; `experiment` là tham chiếu tới `tests!A2`, `tests!A3`…

## Yêu cầu

- `z_score` = (tỷ lệ B − tỷ lệ A) ÷ √(p × (1 − p) × (1/khách A + 1/khách B)), dùng tỷ lệ chưa làm tròn.
- p = **toàn bộ** người mua ÷ **toàn bộ** khách của hai nhóm.
- `verdict`: trên 1,96 → `B better`, dưới −1,96 → `B worse`, còn lại `Not proven`.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | Thử nghiệm |
| 2 | `rate_a` | conversion của A, 4 chữ số |
| 3 | `rate_b` | conversion của B, 4 chữ số |
| 4 | `z_score` | z-score, 2 chữ số |
| 5 | `verdict` | B better, B worse hoặc Not proven |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| experiment | rate_a | rate_b | z_score | verdict |
|---|---|---|---|---|
| Free gift | 0.0399 | 0.052 | 2.74 | B better |
| New photo | 0.06 | 0.061 | 0.25 | Not proven |
| Red button | 0.05 | 0.054 | 1.05 | Not proven |
| Long form | 0.07 | 0.057 | -2.95 | B worse |
| Reviews on top | 0.0301 | 0.039 | 2.8 | B better |
| Fast checkout | 0.05 | 0.053 | 0.74 | Not proven |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SQRT`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
