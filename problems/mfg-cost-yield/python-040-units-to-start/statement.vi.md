# Phải bắt đầu bao nhiêu sản phẩm?

> Chủ đề: **Chi phí, BOM và yield** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Khách cần sản phẩm đạt, mà công đoạn nào cũng hao một ít. Hãy dùng yield tháng trước để lên số lượng bắt đầu.

## Dữ liệu

**`steps`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `step_no` | int | Thứ tự công đoạn |
| `step` | str | Công đoạn |
| `started` | int | Số bắt đầu tháng trước |
| `good` | int | Số đạt tháng trước |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `units_needed` | int | Số sản phẩm đạt cần có |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(steps, orders):
    ...
```

## Yêu cầu

- Yield của một công đoạn = đạt / bắt đầu. `total_yield_pct` = **tích** yield các công đoạn × 100, 2 chữ số.
- `units_to_start` = số cần / yield tổng (chưa làm tròn), làm tròn **lên**.
- `expected_scrap` = số bắt đầu − số cần. `weakest_step` = công đoạn có yield thấp nhất.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `units_needed` | Số đạt cần có |
| 3 | `total_yield_pct` | Yield qua mọi công đoạn |
| 4 | `units_to_start` | Số lượng bắt đầu |
| 5 | `expected_scrap` | Phế phẩm dự kiến |
| 6 | `weakest_step` | Công đoạn yếu nhất |

**Sắp xếp:** `product` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| product | units_needed | total_yield_pct | units_to_start | expected_scrap | weakest_step |
|---|---|---|---|---|---|
| Basket | 620 | 86.3 | 719 | 99 | Weld |
| Fork | 400 | 78.57 | 510 | 110 | Weld |
| Frame | 820 | 79.97 | 1026 | 206 | Paint |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
