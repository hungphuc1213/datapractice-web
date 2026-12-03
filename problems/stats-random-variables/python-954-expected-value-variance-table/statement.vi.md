# Kỳ vọng và phương sai từ bảng phân phối xác suất

> Chủ đề: **Biến ngẫu nhiên & phân phối thường gặp** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BunBo Express** (hư cấu). Quản lý từng cửa hàng đã ước lượng xác suất cho từng số đơn trong giờ trưa. Hãy biến các bảng đó thành số đơn kỳ vọng và độ phân tán để xếp ca.

## Dữ liệu

**`order_dist`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `orders` | int | Số đơn trong giờ trưa (k) |
| `prob` | float | P(X = k) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(order_dist):
    ...
```

## Yêu cầu

- Mỗi `store` một dòng; xác suất của mỗi cửa hàng cộng lại bằng 1.
- `expected_orders` = E[X] = Σ k · P(X = k).
- `variance` = E[X²] − (E[X])²; `sd` = √variance.
- Làm tròn **3 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `expected_orders` | E[X] |
| 3 | `variance` | Var(X) |
| 4 | `sd` | SD(X) |

**Sắp xếp:** `store` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| store | expected_orders | variance | sd |
|---|---|---|---|
| A | 7.537 | 1.755 | 1.325 |
| B | 6.732 | 1.836 | 1.355 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
