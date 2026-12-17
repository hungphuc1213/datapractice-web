# Chọn cột cho bảng menu

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Nhóm thiết kế đang in bảng menu mới và chỉ cần ba cột với tên dễ hiểu hơn.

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

- Trả về **mọi** món (không lọc).
- Chỉ giữ `item_name`, `category` và `price`, đổi tên như bảng Kết quả.
- Giữ nguyên giá trị.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `name` | `item_name` |
| 2 | `section` | `category` |
| 3 | `price_usd` | `price` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (18/18 dòng)

| name | section | price_usd |
|---|---|---|
| Caffe Latte | Espresso | 4.1 |
| DECAF LATTE | Espresso | 4.6 |
| Chocolate Cookie | Bakery | 2.9 |
| Pumpkin Spice Latte | Seasonal | 6.5 |
| Americano | Espresso | 4.5 |
| Gingerbread Latte | Seasonal | 6.5 |
| Banana Bread | Bakery | 3.5 |
| Nitro Cold Brew | Cold Brew | 5.4 |
| Peppermint Mocha | Seasonal | 7.2 |
| Cherry Blossom Latte | Seasonal | 6.9 |
| Almond Croissant | Bakery | 3.75 |
| Ham Cheese Toastie | Bakery | 4.85 |
| Mango Tea Frappe | Seasonal | 4.85 |
| CHERRY BLOSSOM LATTE | Seasonal | 5.35 |
| Mango Tea Frappe | Seasonal | 5.2 |
| Jasmine Green Tea | Tea | 3.75 |
| chai latte | Tea | 3.15 |
| Lemon Ginger Tea | Tea | 4.75 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
