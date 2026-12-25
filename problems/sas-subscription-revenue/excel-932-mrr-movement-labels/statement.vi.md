# Gắn nhãn cho từng thay đổi MRR

> Chủ đề: **Doanh thu thuê bao và MRR** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Phòng tài chính gửi MRR của hai tháng. Trước khi cộng doanh thu mới và churn, mỗi tài khoản cần được gắn đúng nhãn.

## Dữ liệu

**Sheet `accounts`** — 6 tài khoản ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `account` | văn bản | Tài khoản khách hàng |
| B | `mrr_may` | số (nguyên) | MRR tháng 5 (nghìn VND), 0 = chưa là khách |
| C | `mrr_june` | số (nguyên) | MRR tháng 6 (nghìn VND), 0 = không còn là khách |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `accounts` một dòng đáp án; `account` là tham chiếu tới `accounts!A2`, `accounts!A3`…

## Yêu cầu

- `movement`: tháng 5 bằng 0 → `New`; tháng 6 bằng 0 → `Churn`; tăng → `Expansion`; giảm → `Contraction`; bằng nhau → `No change`.
- `retained` là giá trị nhỏ hơn trong hai MRR. Tài khoản mới chưa giữ được gì, và phần tăng thêm không được tính.
- `arr_june` = MRR tháng 6 × 12.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `account` | Tài khoản khách hàng |
| 2 | `change` | tháng 6 − tháng 5 |
| 3 | `movement` | `New`, `Churn`, `Expansion`, `Contraction` hoặc `No change` |
| 4 | `arr_june` | MRR tháng 6 × 12 |
| 5 | `retained` | phần MRR của tháng 5 vẫn còn giữ được |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| account | change | movement | arr_june | retained |
|---|---|---|---|---|
| Lumi Studio | 700 | Expansion | 76800 | 5700 |
| Bright Dental | -4800 | Churn | 0 | 0 |
| Hoang Gia Foods | 1500 | New | 18000 | 0 |
| Pixel Forge | -300 | Contraction | 26400 | 2200 |
| Song Hong Travel | 0 | No change | 70800 | 5900 |
| Vela Bikes | 1000 | Expansion | 36000 | 2000 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
