# Khoảng tin cậy 95% của tỷ lệ chuyển đổi

> Chủ đề: **Chọn mẫu & ước lượng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Team marketing của **LearnLoop** (hư cấu) muốn có tỷ lệ chuyển đổi của từng kênh kèm khoảng tin cậy 95%, để không suy diễn quá mức từ những chênh lệch nhỏ.

## Dữ liệu

**`daily_traffic`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | datetime64 | Ngày |
| `channel` | str | Kênh truy cập |
| `sessions` | int | Số phiên trong ngày |
| `conversions` | int | Số phiên có chuyển đổi |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_traffic):
    ...
```

## Yêu cầu

- Theo `channel`: tổng `sessions` và conversion_rate = tổng conversions / tổng sessions.
- se = √(p × (1 − p) / n) với n = tổng số phiên của kênh; khoảng tin cậy = p ± 1.96 × se.
- Làm tròn `conversion_rate`, `ci_low`, `ci_high` **4 chữ số thập phân**; sắp `conversion_rate` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `sessions` | Tổng số phiên |
| 3 | `conversion_rate` | Tỷ lệ chuyển đổi gộp, 4 chữ số |
| 4 | `ci_low` | Cận dưới khoảng tin cậy 95%, 4 chữ số |
| 5 | `ci_high` | Cận trên khoảng tin cậy 95%, 4 chữ số |

**Sắp xếp:** `conversion_rate` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| channel | sessions | conversion_rate | ci_low | ci_high |
|---|---|---|---|---|
| Paid search | 10452 | 0.0541 | 0.0497 | 0.0584 |
| Organic | 11227 | 0.0321 | 0.0288 | 0.0353 |
| Social | 7537 | 0.015 | 0.0122 | 0.0177 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
