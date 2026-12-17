# Đơn nhiều ly đầu tháng 2

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Nhóm thanh toán kiểm tra các đơn **từ 2 ly trở lên** trả bằng thẻ hoặc ví điện tử trong hai tuần đầu tháng 2/2026.

Bài này chỉ dùng bảng `orders`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã dòng đơn (duy nhất) |
| `store_id` | int | Cửa hàng (1-4) |
| `item_id` | int | Món được gọi (`menu_items.item_id`) |
| `quantity` | int | Số ly / cái, luôn >= 1 |
| `order_date` | datetime64 | Ngày đặt |
| `payment_method` | str | `'card'`, `'cash'` hoặc `'mobile'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- `order_date` từ **2026-02-01 đến 2026-02-14, tính cả hai ngày**.
- `quantity >= 2`.
- `payment_method` là `'card'` hoặc `'mobile'`.
- Trả về `order_id`, `order_date`, `store_id`, `quantity`, `payment_method`, sắp theo `order_date`, rồi `order_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `order_date` | Ngày đặt |
| 3 | `store_id` | Cửa hàng |
| 4 | `quantity` | Số lượng |
| 5 | `payment_method` | Hình thức thanh toán |

**Sắp xếp:** `order_date` tăng dần, rồi `order_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| order_id | order_date | store_id | quantity | payment_method |
|---|---|---|---|---|
| 2001 | 2026-02-01 | 1 | 2 | card |
| 1011 | 2026-02-05 | 1 | 2 | mobile |
| 1013 | 2026-02-12 | 2 | 3 | card |
| 1018 | 2026-02-12 | 3 | 5 | card |
| 2002 | 2026-02-14 | 2 | 3 | mobile |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
