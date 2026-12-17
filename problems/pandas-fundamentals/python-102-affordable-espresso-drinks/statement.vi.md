# Lọc đồ uống espresso dưới mức giá

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Một chương trình cho sinh viên sẽ giới thiệu các đồ uống espresso có giá **dưới 4.50 USD**.

Bài này chỉ dùng bảng `menu_items`.

## Dữ liệu

**`menu_items`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `item_id` | int | Mã món (duy nhất) |
| `item_name` | str | Tên trên bảng menu (chữ hoa thường không thống nhất) |
| `category` | str | `'Espresso'`, `'Tea'`, `'Cold Brew'`, `'Bakery'` hoặc `'Seasonal'` |
| `size` | str | `'Small'`, `'Medium'`, `'Large'`, hoặc `'One Size'` với đồ ăn |
| `price` | float | Giá (USD) |
| `calories` | int | Lượng calo; **thiếu (NaN)** khi chưa đo |
| `is_seasonal` | bool | `True` với món bán theo mùa |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(menu_items):
    ...
```

## Yêu cầu

- `category` là `'Espresso'` **và** `price < 4.50` (món đúng 4.50 **không** được lấy).
- Trả về `item_id`, `item_name`, `size`, `price`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `item_name` | Tên món |
| 3 | `size` | Cỡ |
| 4 | `price` | Giá |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| item_id | item_name | size | price |
|---|---|---|---|
| 1 | Caffe Latte | Medium | 4.1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
