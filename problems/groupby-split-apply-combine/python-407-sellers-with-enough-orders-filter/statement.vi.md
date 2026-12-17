# Người bán có ít nhất 5 đơn đã giao (filter)

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Giá trị đơn trung bình chỉ được báo cáo cho người bán có đủ lịch sử: ít nhất 5 đơn đã giao.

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
- Giữ các **đơn** của người bán có ít nhất 5 đơn đã giao (`groupby(...).filter(...)`).
- Trả về các đơn đó với `order_id`, `seller_id`, `gross_amount`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `seller_id` | Người bán |
| 3 | `gross_amount` | Giá trị đơn |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (13/13 dòng)

| order_id | seller_id | gross_amount |
|---|---|---|
| 9000 | 1 | 30 |
| 9001 | 1 | 30 |
| 9005 | 1 | 20.51 |
| 9006 | 5 | 70.94 |
| 9007 | 1 | 277.76 |
| 9008 | 5 | 196.6 |
| 9013 | 1 | 48.58 |
| 9014 | 5 | 106.61 |
| 9015 | 5 | 234.6 |
| 9016 | 5 | 38.39 |
| 9017 | 5 | 82.88 |
| 9018 | 5 | 68.26 |
| 9027 | 5 | 59.37 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
