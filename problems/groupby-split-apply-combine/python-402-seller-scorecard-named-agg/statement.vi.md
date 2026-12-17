# Scorecard người bán (named aggregation)

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Quản lý tài khoản xem mỗi người bán một dòng bảng điểm, tính trên mọi đơn của họ.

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

- Theo `seller_id`: `orders` = số đơn, `customers` = số khách **khác nhau**, `avg_items` = trung bình `items` làm tròn **2 chữ số thập phân**, `max_order` = `gross_amount` lớn nhất.
- Tính mọi trạng thái.
- Trả về `seller_id`, `orders`, `customers`, `avg_items`, `max_order`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `seller_id` | Người bán |
| 2 | `orders` | Số đơn |
| 3 | `customers` | Số khách khác nhau |
| 4 | `avg_items` | Số sản phẩm trung bình, 2 chữ số thập phân |
| 5 | `max_order` | Giá trị đơn lớn nhất |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| seller_id | orders | customers | avg_items | max_order |
|---|---|---|---|---|
| 1 | 6 | 6 | 2.5 | 338.65 |
| 2 | 7 | 7 | 3.57 | 249.46 |
| 3 | 5 | 5 | 3.2 | 187.83 |
| 4 | 2 | 2 | 5 | 508.49 |
| 5 | 10 | 7 | 3.3 | 239.17 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
