# Tính số ngày quá hạn (DPD)

> Chủ đề: **Rủi ro tín dụng và chất lượng khoản vay** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). DPD không có sẵn. Phải suy ra từ lịch trả nợ và các khoản đã trả, trong đó mỗi khoản trả sẽ bù cho kỳ nợ lâu nhất chưa thanh toán.

## Dữ liệu

**`schedule`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | int | Khoản vay |
| `instalment_no` | int | 1 đến 5 |
| `due_date` | datetime64 | Ngày đến hạn |
| `amount_due` | int | Số tiền của kỳ (VND) |

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | int | Khoản vay |
| `paid_date` | datetime64 | Ngày trả, đều trước 30/6/2026 |
| `amount` | int | Số tiền trả; có thể chỉ đủ một phần hoặc đủ nhiều kỳ (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(schedule, payments):
    ...
```

## Yêu cầu

- Tính đến **30/6/2026**, cả năm kỳ đều đã đến hạn. Tiền trả bù cho kỳ lâu nhất trước.
- `overdue_amount` = tổng phải trả − tổng đã trả (0 khi đã trả đủ). Có khoản vay chưa trả lần nào.
- `dpd` = số ngày từ hạn của **kỳ lâu nhất chưa được bù đủ** đến 30/6; 0 khi không còn nợ quá hạn. `risk_group`: `current` (0), `1-30`, `31-90`, `90+`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `loan_id` | Khoản vay |
| 2 | `overdue_amount` | Số tiền quá hạn (VND) |
| 3 | `dpd` | Số ngày quá hạn |
| 4 | `risk_group` | Nhóm rủi ro |

**Sắp xếp:** `dpd` giảm dần, rồi `loan_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/12 dòng)

| loan_id | overdue_amount | dpd | risk_group |
|---|---|---|---|
| 2 | 13500000 | 149 | 90+ |
| 6 | 9200000 | 113 | 90+ |
| 4 | 5400000 | 80 | 31-90 |
| 11 | 6250000 | 69 | 31-90 |
| 10 | 2200000 | 43 | 31-90 |
| 3 | 5550000 | 40 | 31-90 |
| 9 | 4800000 | 40 | 31-90 |
| 5 | 4200000 | 38 | 31-90 |
| 7 | 4000000 | 20 | 1-30 |
| 8 | 2000000 | 13 | 1-30 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
