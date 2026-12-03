# Bayes: cảnh báo gian lận đúng bao nhiêu phần trăm?

> Chủ đề: **Xác suất cơ bản** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **PayLink**, một ví điện tử (hư cấu). Các nhà cung cấp quảng cáo mô hình chống gian lận 'chính xác 99%'. Team rủi ro cần biết nhân viên sẽ phải duyệt bao nhiêu cảnh báo, và bao nhiêu trong số đó là gian lận thật.

## Dữ liệu

**`alert_models`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `model` | str | Mô hình phát hiện gian lận |
| `fraud_rate` | float | Tỷ lệ giao dịch gian lận (base rate) |
| `sensitivity` | float | P(cảnh báo | gian lận) |
| `false_positive_rate` | float | P(cảnh báo | không gian lận) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(alert_models):
    ...
```

## Yêu cầu

- Mỗi mô hình một dòng.
- `alert_rate_pct` = P(cảnh báo) × 100 = (sensitivity × fraud_rate + false_positive_rate × (1 − fraud_rate)) × 100, **3 chữ số**.
- `precision_pct` = P(gian lận | cảnh báo) × 100 theo định lý Bayes = sensitivity × fraud_rate / P(cảnh báo) × 100, **2 chữ số**.
- `alerts_per_10k` = số cảnh báo kỳ vọng trên 10.000 giao dịch, **1 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `model` | Mô hình |
| 2 | `alert_rate_pct` | % giao dịch bị cảnh báo |
| 3 | `precision_pct` | % cảnh báo là gian lận thật |
| 4 | `alerts_per_10k` | Số cảnh báo trên 10.000 giao dịch |

**Sắp xếp:** `precision_pct` cao → thấp, rồi `model` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| model | alert_rate_pct | precision_pct | alerts_per_10k |
|---|---|---|---|
| ML Basic | 2.415 | 17.6 | 241.5 |
| RuleSet v1 | 1.196 | 16.56 | 119.6 |
| RuleSet v2 | 5.075 | 1.58 | 507.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
