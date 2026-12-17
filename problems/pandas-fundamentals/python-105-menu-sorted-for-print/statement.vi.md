# Sắp xếp menu để in

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Menu in liệt kê các nhóm theo bảng chữ cái, trong mỗi nhóm món đắt nhất đứng trước.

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

- Trả về mọi món với `item_id`, `category`, `item_name`, `price`.
- Sắp theo `category` A→Z, rồi `price` từ cao xuống thấp, rồi `item_id` tăng dần (phân định khi bằng nhau).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `category` | Nhóm món |
| 3 | `item_name` | Tên món |
| 4 | `price` | Giá |

**Sắp xếp:** `category` tăng dần, `price` giảm dần, `item_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (18/18 dòng)

| item_id | category | item_name | price |
|---|---|---|---|
| 12 | Bakery | Ham Cheese Toastie | 4.85 |
| 11 | Bakery | Almond Croissant | 3.75 |
| 7 | Bakery | Banana Bread | 3.5 |
| 3 | Bakery | Chocolate Cookie | 2.9 |
| 8 | Cold Brew | Nitro Cold Brew | 5.4 |
| 2 | Espresso | DECAF LATTE | 4.6 |
| 5 | Espresso | Americano | 4.5 |
| 1 | Espresso | Caffe Latte | 4.1 |
| 9 | Seasonal | Peppermint Mocha | 7.2 |
| 10 | Seasonal | Cherry Blossom Latte | 6.9 |
| 4 | Seasonal | Pumpkin Spice Latte | 6.5 |
| 6 | Seasonal | Gingerbread Latte | 6.5 |
| 14 | Seasonal | CHERRY BLOSSOM LATTE | 5.35 |
| 15 | Seasonal | Mango Tea Frappe | 5.2 |
| 13 | Seasonal | Mango Tea Frappe | 4.85 |
| 18 | Tea | Lemon Ginger Tea | 4.75 |
| 16 | Tea | Jasmine Green Tea | 3.75 |
| 17 | Tea | chai latte | 3.15 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
