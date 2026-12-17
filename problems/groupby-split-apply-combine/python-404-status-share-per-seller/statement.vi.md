# Cơ cấu trạng thái đơn của từng người bán

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Bộ phận an toàn giao dịch theo dõi tỉ trọng đơn hủy và hoàn của từng người bán.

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

- Theo `seller_id`, tỉ trọng đơn của người bán ở mỗi trạng thái, tính bằng phần trăm làm tròn **1 chữ số thập phân**.
- Mỗi người bán một dòng với các cột `seller_id`, `delivered_pct`, `cancelled_pct`, `returned_pct`; trạng thái người bán chưa từng có cho ra **0**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `seller_id` | Người bán |
| 2 | `delivered_pct` | % đã giao |
| 3 | `cancelled_pct` | % bị hủy |
| 4 | `returned_pct` | % bị hoàn |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| seller_id | delivered_pct | cancelled_pct | returned_pct |
|---|---|---|---|
| 1 | 83.3 | 16.7 | 0 |
| 2 | 42.9 | 42.9 | 14.3 |
| 3 | 80 | 20 | 0 |
| 4 | 100 | 0 | 0 |
| 5 | 80 | 20 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
