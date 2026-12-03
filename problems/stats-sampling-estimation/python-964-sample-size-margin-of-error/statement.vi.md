# Cần bao nhiêu người trả lời? Cỡ mẫu theo sai số biên

> Chủ đề: **Chọn mẫu & ước lượng** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Fluentio** (hư cấu). Team nghiên cứu lên kế hoạch nhiều khảo sát và hỏi mỗi khảo sát cần bao nhiêu câu trả lời để khoảng tin cậy 95% có độ rộng ± sai số biên.

## Dữ liệu

**`surveys`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `survey` | str | Khảo sát |
| `expected_rate` | float | Tỷ lệ dự kiến p (0-1) |
| `margin_pct` | float | Sai số biên mong muốn, tính theo điểm phần trăm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(surveys):
    ...
```

## Yêu cầu

- Giữ mọi cột của `surveys` và thêm hai cột.
- `sample_size` = ⌈1.96² · p(1 − p) / E²⌉ với p = expected_rate và E = margin_pct / 100 (luôn làm tròn **lên**).
- `sample_size_worst_case` = cùng công thức với p = 0.5 (khi chưa biết gì về p).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `survey` | Khảo sát |
| 2 | `expected_rate` | p dự kiến |
| 3 | `margin_pct` | Sai số biên (điểm %) |
| 4 | `sample_size` | Số người trả lời cần có |
| 5 | `sample_size_worst_case` | Cần có với p = 0.5 |

**Sắp xếp:** `survey` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| survey | expected_rate | margin_pct | sample_size | sample_size_worst_case |
|---|---|---|---|---|
| Churn survey | 0.54 | 5 | 382 | 385 |
| Feature poll | 0.89 | 5 | 151 | 385 |
| NPS pulse | 0.64 | 4 | 554 | 601 |
| Price survey | 0.71 | 1 | 7910 | 9604 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
