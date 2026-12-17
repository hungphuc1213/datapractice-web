# Đơn có giá trị cao hơn trung bình ngành hàng

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Nhóm upsell tìm các đơn đã giao lớn hơn đơn đã giao trung bình của ngành.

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
- `category_avg` = trung bình `gross_amount` của các đơn đã giao cùng ngành, làm tròn **2 chữ số thập phân**.
- Giữ đơn có `gross_amount` lớn hơn hẳn trung bình ngành **chưa làm tròn**.
- Trả về `order_id`, `category`, `gross_amount`, `category_avg`, sắp theo `category`, rồi `gross_amount` từ cao xuống thấp, rồi `order_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `category` | Ngành hàng |
| 3 | `gross_amount` | Giá trị đơn |
| 4 | `category_avg` | Trung bình ngành, 2 chữ số thập phân |

**Sắp xếp:** `category` tăng dần, rồi `gross_amount` giảm dần, rồi `order_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (11/11 dòng)

| order_id | category | gross_amount | category_avg |
|---|---|---|---|
| 9017 | Beauty | 82.88 | 50 |
| 9006 | Beauty | 70.94 | 50 |
| 9026 | Books | 69.91 | 47.29 |
| 9023 | Books | 66.97 | 47.29 |
| 9011 | Books | 48.47 | 47.29 |
| 9020 | Electronics | 508.49 | 340.28 |
| 9019 | Fashion | 187.83 | 103.73 |
| 9004 | Fashion | 107.35 | 103.73 |
| 9014 | Fashion | 106.61 | 103.73 |
| 9008 | Home | 196.6 | 117.5 |
| 9028 | Home | 123.18 | 117.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
