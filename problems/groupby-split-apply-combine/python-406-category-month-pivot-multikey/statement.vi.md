# Doanh thu theo ngành và tháng

> Chủ đề: **GroupBy & tổng hợp dữ liệu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopSphere**, một sàn thương mại điện tử (hư cấu) ở Đông Nam Á. `orders` có mỗi đơn một dòng và `sellers` mô tả các shop bán trên sàn. Tài chính muốn doanh thu ròng đã giao theo ngành và tháng. Ròng = giá trị trước giảm trừ giảm giá, discount thiếu nghĩa là không giảm giá.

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
- `month` = tháng đặt dạng văn bản `'YYYY-MM'`.
- `net_revenue` = tổng `gross_amount - discount` (discount thiếu = 0) theo `category` và `month`, làm tròn **2 chữ số thập phân**.
- Trả về `category`, `month`, `net_revenue`, sắp theo `category`, rồi `month`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | Ngành hàng |
| 2 | `month` | 'YYYY-MM' |
| 3 | `net_revenue` | Doanh thu ròng đã giao, 2 chữ số thập phân |

**Sắp xếp:** `category`, rồi `month`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| category | month | net_revenue |
|---|---|---|
| Beauty | 2026-04 | 91.45 |
| Beauty | 2026-05 | 96.11 |
| Books | 2026-04 | 125.12 |
| Books | 2026-05 | 120.13 |
| Electronics | 2026-04 | 437.66 |
| Electronics | 2026-05 | 508.49 |
| Fashion | 2026-04 | 217.36 |
| Fashion | 2026-05 | 273.12 |
| Home | 2026-04 | 346.83 |
| Home | 2026-05 | 98.54 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
