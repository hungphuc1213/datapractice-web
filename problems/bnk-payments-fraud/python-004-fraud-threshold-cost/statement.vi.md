# Chọn ngưỡng cảnh báo gian lận

> Chủ đề: **Thanh toán và gian lận** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Một mô hình chấm điểm rủi ro từ 0 đến 100 cho mỗi giao dịch. Ngưỡng thấp bắt được nhiều gian lận hơn nhưng tạo thêm nhiều lượt kiểm tra thủ công. Trưởng bộ phận thanh toán hỏi ngưỡng nào tốn ít tiền nhất.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | int | Giao dịch |
| `risk_score` | int | Điểm của mô hình, 0 đến 100 |
| `amount` | int | Số tiền (VND) |
| `is_fraud` | int | 1 = gian lận đã xác nhận |

**`settings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `review_cost` | int | Chi phí một lượt kiểm tra thủ công (VND, một dòng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(payments, settings):
    ...
```

## Yêu cầu

- Thử các ngưỡng **50, 70 và 90**. Giao dịch là cảnh báo khi `risk_score` ≥ ngưỡng.
- `precision_pct` = tỷ lệ gian lận trong các cảnh báo; `recall_pct` = tỷ lệ gian lận bắt được trên mọi gian lận; 2 chữ số.
- `missed_fraud` = số tiền gian lận không có cảnh báo.
- `total_cost` = `missed_fraud` + `review_cost` × số cảnh báo (cảnh báo nào cũng phải kiểm tra, đúng hay sai).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `threshold` | Ngưỡng |
| 2 | `alerts` | Số giao dịch phải kiểm tra |
| 3 | `precision_pct` | Precision (%) |
| 4 | `recall_pct` | Recall (%) |
| 5 | `missed_fraud` | Số tiền gian lận bị lọt (VND) |
| 6 | `total_cost` | Tổng chi phí (VND) |

**Sắp xếp:** `threshold` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| threshold | alerts | precision_pct | recall_pct | missed_fraud | total_cost |
|---|---|---|---|---|---|
| 50 | 42 | 33.33 | 100 | 0 | 2940000 |
| 70 | 23 | 30.43 | 50 | 17100000 | 18710000 |
| 90 | 4 | 75 | 21.43 | 36200000 | 36480000 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
