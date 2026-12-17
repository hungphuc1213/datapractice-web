# Poisson: bếp bị quá tải thường xuyên đến mức nào?

> Chủ đề: **Biến ngẫu nhiên & phân phối thường gặp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FoodRun** (hư cấu). Đơn đến ngẫu nhiên nên số đơn mỗi giờ theo phân phối Poisson. Team vận hành muốn biết mỗi bếp bị quá tải thường xuyên đến mức nào.

## Dữ liệu

**`kitchens`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `kitchen` | str | Bếp |
| `avg_orders_per_hour` | float | Số đơn trung bình mỗi giờ (λ) |
| `capacity_per_hour` | int | Số đơn bếp nấu được trong một giờ |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(kitchens):
    ...
```

## Yêu cầu

- Số đơn mỗi giờ X ~ Poisson(λ = avg_orders_per_hour).
- `p_overload` = P(X > capacity) = 1 − Σ_{i = 0}^{capacity} e^(−λ) λ^i / i!, **4 chữ số**.
- `overloaded_hours_per_week` = p_overload × 84 (12 giờ mở cửa × 7 ngày), **1 chữ số** (từ xác suất chưa làm tròn).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `kitchen` | Bếp |
| 2 | `p_overload` | P(số đơn > năng lực) trong một giờ |
| 3 | `overloaded_hours_per_week` | Số giờ quá tải kỳ vọng mỗi tuần |

**Sắp xếp:** `p_overload` cao → thấp, rồi `kitchen` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| kitchen | p_overload | overloaded_hours_per_week |
|---|---|---|
| Kitchen 1 | 0.6267 | 52.6 |
| Kitchen 2 | 0.4607 | 38.7 |
| Kitchen 3 | 0.3994 | 33.6 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
