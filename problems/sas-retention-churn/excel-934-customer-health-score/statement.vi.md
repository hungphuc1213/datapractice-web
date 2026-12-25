# Điểm sức khỏe khách hàng

> Chủ đề: **Retention và churn** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Đội customer success mỗi ngày gọi được hai khách. Một điểm số cho mỗi tài khoản cho biết nên bắt đầu từ đâu, còn khía cạnh yếu nhất cho biết nên nói về chuyện gì.

## Dữ liệu

**Sheet `accounts`** — 6 tài khoản ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `account` | văn bản | Tài khoản khách hàng |
| B | `usage` | số (nguyên) | Mức sử dụng, 0-100 |
| C | `support` | số (nguyên) | Trải nghiệm hỗ trợ, 0-100 |
| D | `payment` | số (nguyên) | Thanh toán đúng hạn, 0-100 |
| E | `mrr` | số (nguyên) | MRR (nghìn VND) |

**Sheet `weights`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `usage_w` | numeric(8,4) | Trọng số mức sử dụng |
| B | `support_w` | numeric(8,4) | Trọng số hỗ trợ |
| C | `payment_w` | numeric(8,4) | Trọng số thanh toán |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `accounts` một dòng đáp án; `account` là tham chiếu tới `accounts!A2`, `accounts!A3`…

## Yêu cầu

- `score` = Σ điểm từng khía cạnh × trọng số, 1 chữ số.
- Cố định trọng số để dòng nào cũng dùng dòng 2 của `weights`.
- `level` xếp theo `score`: từ 70 → `Healthy`, từ 45 → `Watch`, thấp hơn → `At risk`. Khi bằng điểm, `lowest_area` là khía cạnh đứng trước tính từ trái sang.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `account` | Tài khoản khách hàng |
| 2 | `score` | điểm có trọng số, 1 chữ số |
| 3 | `level` | `Healthy`, `Watch` hoặc `At risk` |
| 4 | `lowest_area` | `Usage`, `Support` hoặc `Payment` |
| 5 | `mrr_at_risk` | MRR khi mức là At risk, ngược lại 0 |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| account | score | level | lowest_area | mrr_at_risk |
|---|---|---|---|---|
| Lumi Studio | 94.9 | Healthy | Support | 0 |
| Bright Dental | 38.3 | At risk | Support | 6500 |
| Hoang Gia Foods | 54.7 | Watch | Usage | 0 |
| Pixel Forge | 69.9 | Watch | Support | 0 |
| Song Hong Travel | 32.9 | At risk | Usage | 3700 |
| Vela Bikes | 65.9 | Watch | Support | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMPRODUCT`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
