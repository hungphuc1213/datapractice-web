# Mọi loại latte, trừ decaf

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Ngày hội Latte sắp đến. Nhóm cần mọi đồ uống có chữ **latte** trong tên với chữ hoa thường bất kỳ, trừ đồ uống decaf.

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

- `item_name` chứa `latte`, **không phân biệt chữ hoa thường** (`'Caffe Latte'`, `'MATCHA LATTE'`, `'latte macchiato'` đều khớp).
- Loại tên chứa `decaf` (không phân biệt chữ hoa thường).
- Trả về `item_id`, `item_name`, `category`, `price`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `item_name` | Tên đúng như đã lưu |
| 3 | `category` | Nhóm món |
| 4 | `price` | Giá |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| item_id | item_name | category | price |
|---|---|---|---|
| 1 | Caffe Latte | Espresso | 4.1 |
| 4 | Pumpkin Spice Latte | Seasonal | 6.5 |
| 6 | Gingerbread Latte | Seasonal | 6.5 |
| 10 | Cherry Blossom Latte | Seasonal | 6.9 |
| 14 | CHERRY BLOSSOM LATTE | Seasonal | 5.35 |
| 17 | chai latte | Tea | 3.15 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
