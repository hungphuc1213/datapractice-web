# Tỉ trọng của mỗi đơn trong người bán (transform)

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Để phát hiện đơn lớn đột xuất, analyst so sánh mỗi đơn đã giao với tổng giá trị đã giao của người bán đó.

Bài này chỉ dùng bảng `orders`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn (duy nhất) |
| `customer_id` | int | Mã khách hàng |
| `seller_id` | int | Người bán (`sellers.seller_id`) |
| `category` | str | Ngành hàng, ví dụ `'Electronics'`, `'Fashion'`, `'Home'`, `'Beauty'`, `'Books'` |
| `order_date` | datetime64 | Ngày đặt |
| `items` | int | Số sản phẩm |
| `gross_amount` | float | Giá trị trước giảm giá (USD) |
| `discount` | float | Giảm giá (USD); **thiếu (NaN)** khi không dùng voucher |
| `status` | str | `'delivered'`, `'cancelled'` hoặc `'returned'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Chỉ đơn đã giao.
- `seller_total` = tổng `gross_amount` của các đơn đã giao của người bán (cùng giá trị trên mọi dòng của người bán đó), làm tròn **2 chữ số thập phân**.
- `share_pct` = `gross_amount / seller_total * 100` (dùng tổng chưa làm tròn), làm tròn **1 chữ số thập phân**.
- Mỗi đơn đã giao một dòng: `order_id`, `seller_id`, `gross_amount`, `seller_total`, `share_pct`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `seller_id` | Người bán |
| 3 | `gross_amount` | Giá trị đơn |
| 4 | `seller_total` | Tổng đã giao của người bán |
| 5 | `share_pct` | Tỉ trọng đơn (%) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (22/22 dòng)

| order_id | seller_id | gross_amount | seller_total | share_pct |
|---|---|---|---|---|
| 9000 | 1 | 30 | 406.85 | 7.4 |
| 9001 | 1 | 30 | 406.85 | 7.4 |
| 9004 | 2 | 107.35 | 279 | 38.5 |
| 9005 | 1 | 20.51 | 406.85 | 5 |
| 9006 | 5 | 70.94 | 857.65 | 8.3 |
| 9007 | 1 | 277.76 | 406.85 | 68.3 |
| 9008 | 5 | 196.6 | 857.65 | 22.9 |
| 9011 | 2 | 48.47 | 279 | 17.4 |
| 9013 | 1 | 48.58 | 406.85 | 11.9 |
| 9014 | 5 | 106.61 | 857.65 | 12.4 |
| 9015 | 5 | 234.6 | 857.65 | 27.4 |
| 9016 | 5 | 38.39 | 857.65 | 4.5 |
| 9017 | 5 | 82.88 | 857.65 | 9.7 |
| 9018 | 5 | 68.26 | 857.65 | 8 |
| 9019 | 3 | 187.83 | 374.26 | 50.2 |
| 9020 | 4 | 508.49 | 575.46 | 88.4 |
| 9023 | 4 | 66.97 | 575.46 | 11.6 |
| 9025 | 3 | 25.66 | 374.26 | 6.9 |
| 9026 | 3 | 69.91 | 374.26 | 18.7 |
| 9027 | 5 | 59.37 | 857.65 | 6.9 |
| 9028 | 2 | 123.18 | 279 | 44.2 |
| 9029 | 3 | 90.86 | 374.26 | 24.3 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
