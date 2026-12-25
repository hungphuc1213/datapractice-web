# Sản phẩm nào hay được mua cùng nhau?

> Chủ đề: **Khuyến mãi và giỏ hàng** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Team merchandising muốn tạo combo. Sữa xuất hiện cùng mọi thứ chỉ vì sữa bán chạy, nên đếm số cặp là chưa đủ. **Lift** loại bỏ ảnh hưởng của độ phổ biến.

## Dữ liệu

**`order_items`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `product` | str | Sản phẩm; một sản phẩm có thể xuất hiện hai lần trong một đơn |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(order_items):
    ...
```

## Yêu cầu

- Mỗi sản phẩm chỉ tính **một lần trong một đơn**.
- Mỗi cặp một dòng, `product_a` < `product_b` (theo bảng chữ cái), mua cùng nhau trong **ít nhất 3** đơn.
- `confidence_pct` = P(b | a) = số đơn có cả hai / số đơn có `product_a` × 100, 2 chữ số.
- `lift` = P(a và b) / (P(a) × P(b)), 3 chữ số, trong đó P là tỷ trọng trên tổng số đơn.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_a` | Sản phẩm thứ nhất |
| 2 | `product_b` | Sản phẩm thứ hai |
| 3 | `orders_together` | Số đơn có cả hai |
| 4 | `confidence_pct` | P(b | a) tính bằng % |
| 5 | `lift` | Trên 1: mua cùng nhau nhiều hơn ngẫu nhiên |

**Sắp xếp:** `lift` giảm dần, rồi `product_a`, `product_b` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| product_a | product_b | orders_together | confidence_pct | lift |
|---|---|---|---|---|
| Coffee | Sugar | 9 | 64.29 | 1.342 |
| Bread | Sugar | 9 | 60 | 1.252 |
| Bread | Coffee | 5 | 33.33 | 1.143 |
| Coffee | Milk | 3 | 21.43 | 0.735 |
| Sugar | Tea | 3 | 13.04 | 0.482 |
| Milk | Sugar | 3 | 21.43 | 0.447 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
