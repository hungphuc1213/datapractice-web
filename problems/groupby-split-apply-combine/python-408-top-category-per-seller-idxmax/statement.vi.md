# Ngành hàng bán chạy nhất của từng người bán (idxmax)

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Quản lý ngành hàng muốn biết ngành chủ lực của mỗi người bán theo doanh thu đã giao.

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

- Chỉ đơn đã giao; doanh thu = tổng `gross_amount` theo người bán và ngành.
- Mỗi người bán giữ ngành có doanh thu cao nhất; nếu bằng nhau giữ ngành **đứng trước theo bảng chữ cái**.
- Thêm `seller_name` từ `sellers`. Người bán không có đơn đã giao không xuất hiện.
- Trả về `seller_id`, `seller_name`, `top_category`, `revenue` (2 chữ số thập phân), sắp theo `seller_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `seller_id` | Người bán |
| 2 | `seller_name` | Tên shop |
| 3 | `top_category` | Ngành có doanh thu cao nhất |
| 4 | `revenue` | Doanh thu của ngành đó, 2 chữ số thập phân |

**Sắp xếp:** `seller_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| seller_id | seller_name | top_category | revenue |
|---|---|---|---|
| 1 | Lumen Tech | Electronics | 277.76 |
| 2 | Urban Thread | Home | 123.18 |
| 3 | Casa Verde | Fashion | 187.83 |
| 4 | Glow Lab | Electronics | 508.49 |
| 5 | Page Turner | Home | 255.97 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
