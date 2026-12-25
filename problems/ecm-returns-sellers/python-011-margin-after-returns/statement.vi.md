# Lợi nhuận sau hoàn trả

> Chủ đề: **Hoàn trả và chất lượng seller** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Một sản phẩm bán chạy nhưng bị trả nhiều có thể lãi ít hơn một sản phẩm bình thường mà khách giữ lại. Hãy tính số tiền thật sự còn lại của từng sản phẩm.

## Dữ liệu

**`order_items`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `item_id` | int | Món hàng đã bán |
| `product` | str | Sản phẩm |
| `price` | int | Giá khách trả (VND) |
| `unit_cost` | int | Giá vốn |
| `shipping_cost` | int | Phí giao đi |

**`returns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `item_id` | int | Món bị trả |
| `return_cost` | int | Phí gửi về và kiểm hàng |
| `resellable` | str | 'yes' = bán lại được, 'no' = bỏ đi |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(order_items, returns):
    ...
```

## Yêu cầu

- `margin_before` = tổng giá bán − giá vốn − ship, như thể không món nào bị trả.
- Món bị trả được hoàn tiền toàn bộ nên không có doanh thu. Nó tốn `shipping_cost` + `return_cost`, cộng `unit_cost` **chỉ khi không bán lại được**.
- `margin_after` = tổng theo quy tắc đó. `return_rate_pct` = số món trả / số món bán × 100, 2 chữ số. `profit_per_item` = `margin_after` / số món bán, 0 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `items` | Số món bán |
| 3 | `return_rate_pct` | Tỷ lệ hoàn trả (%) |
| 4 | `margin_before` | Lợi nhuận trước hoàn trả (VND) |
| 5 | `margin_after` | Lợi nhuận sau hoàn trả (VND) |
| 6 | `profit_per_item` | Mỗi món bán (VND) |

**Sắp xếp:** `profit_per_item` tăng dần (tệ nhất trước), rồi `product` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| product | items | return_rate_pct | margin_before | margin_after | profit_per_item |
|---|---|---|---|---|---|
| Dress | 21 | 38.1 | 2835000 | 795000 | 37857 |
| T-shirt | 17 | 0 | 748000 | 748000 | 44000 |
| Jacket | 23 | 26.09 | 7728000 | 3026000 | 131565 |
| Shoes | 17 | 23.53 | 4624000 | 3316000 | 195059 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
