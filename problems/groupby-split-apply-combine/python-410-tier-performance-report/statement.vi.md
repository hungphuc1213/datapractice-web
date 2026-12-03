# Báo cáo hiệu quả theo hạng người bán

> Chủ đề: **GroupBy & tổng hợp dữ liệu chuyên sâu** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Ban lãnh đạo so sánh ba hạng người bán trên cùng một bảng.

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

**`sellers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `seller_id` | int | Mã người bán (duy nhất) |
| `seller_name` | str | Tên shop |
| `country` | str | Quốc gia của người bán |
| `joined_date` | datetime64 | Ngày tham gia |
| `tier` | str | `'Mall'`, `'Preferred'` hoặc `'Standard'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders, sellers):
    ...
```

## Yêu cầu

- Thêm `tier` của mỗi đơn từ `sellers` (bằng `map`).
- Theo `tier`: `sellers` = số người bán khác nhau có ít nhất một đơn, `orders` = mọi đơn, `cancel_rate_pct` = số đơn hủy / mọi đơn * 100 (1 chữ số thập phân),
  `delivered_net` = tổng `gross_amount - discount` (discount thiếu = 0) trên các đơn đã giao (2 chữ số thập phân), `net_per_seller` = `delivered_net / sellers` (2 chữ số thập phân, từ tổng chưa làm tròn).
- Trả về `tier`, `sellers`, `orders`, `cancel_rate_pct`, `delivered_net`, `net_per_seller`, sắp theo `net_per_seller` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `tier` | Hạng người bán |
| 2 | `sellers` | Số người bán hoạt động |
| 3 | `orders` | Mọi đơn |
| 4 | `cancel_rate_pct` | Tỉ lệ hủy %, 1 chữ số thập phân |
| 5 | `delivered_net` | Doanh thu ròng đã giao |
| 6 | `net_per_seller` | Doanh thu ròng trên mỗi người bán |

**Sắp xếp:** `net_per_seller` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| tier | sellers | orders | cancel_rate_pct | delivered_net | net_per_seller |
|---|---|---|---|---|---|
| Mall | 1 | 10 | 20 | 762.47 | 762.47 |
| Standard | 3 | 13 | 15.4 | 1305.25 | 435.08 |
| Preferred | 1 | 7 | 42.9 | 247.09 | 247.09 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
