# Phân tích vintage các khoản vay mới

> Chủ đề: **Rủi ro tín dụng và chất lượng khoản vay** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). NPL ratio trộn khoản vay cũ và mới. **Vintage** nhóm khoản vay theo tháng giải ngân và so sánh ở cùng độ tuổi: months on book (MOB). Cách này cho thấy rất sớm khi tiêu chuẩn cho vay bị nới lỏng.

## Dữ liệu

**`loans`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | int | Khoản vay |
| `disbursed_month` | datetime64 | Tháng giải ngân (ngày đầu tháng) |
| `amount` | int | Số tiền cho vay (VND) |

**`monthly_dpd`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | int | Khoản vay |
| `report_month` | datetime64 | Tháng báo cáo (ngày đầu tháng); bắt đầu một tháng sau giải ngân |
| `dpd` | int | Số ngày quá hạn trong tháng đó |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(loans, monthly_dpd):
    ...
```

## Yêu cầu

- MOB = số tháng giữa `disbursed_month` và `report_month`.
- Khoản vay là xấu tại MOB k khi đã từng có `dpd` ≥ 30 **vào bất kỳ lúc nào đến** MOB k, kể cả khi sau đó trả lại bình thường.
- `bad_rate_mob3`, `bad_rate_mob6` = số tiền các khoản vay xấu / số tiền cả vintage × 100, 2 chữ số.
- Khi vintage chưa đủ tuổi tính đến tháng báo cáo mới nhất, trả về `NaN`, không phải 0.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `disbursed_month` | Vintage |
| 2 | `loans` | Số khoản vay |
| 3 | `amount` | Số tiền cho vay |
| 4 | `bad_rate_mob3` | Từng quá hạn 30+ đến MOB 3 (%) |
| 5 | `bad_rate_mob6` | Từng quá hạn 30+ đến MOB 6 (%) |

**Sắp xếp:** `disbursed_month` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| disbursed_month | loans | amount | bad_rate_mob3 | bad_rate_mob6 |
|---|---|---|---|---|
| 2026-01-01 | 7 | 350000000 | 26 | 77.43 |
| 2026-02-01 | 8 | 435000000 | 37.47 | 91.49 |
| 2026-03-01 | 7 | 254000000 | 81.1 |  |
| 2026-04-01 | 7 | 400000000 | 57.5 |  |
| 2026-05-01 | 8 | 518000000 | 65.06 |  |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
