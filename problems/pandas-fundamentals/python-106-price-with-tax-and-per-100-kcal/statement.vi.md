# Giá sau thuế và giá trên 100 kcal

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Bộ phận Tài chính muốn thêm hai cột để so sánh món: giá đã gồm thuế 8% và giá của 100 kcal.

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

- `price_with_tax` = `price * 1.08`, làm tròn **2 chữ số thập phân**.
- `price_per_100kcal` = `price / calories * 100`, làm tròn **2 chữ số thập phân**. Khi `calories` bị thiếu **hoặc bằng 0**, giá trị phải là **thiếu (NaN)** (không chia cho 0).
- Trả về mọi món với `item_id`, `item_name`, `price`, `price_with_tax`, `price_per_100kcal`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `item_name` | Tên món |
| 3 | `price` | Giá |
| 4 | `price_with_tax` | Giá * 1.08, 2 chữ số thập phân |
| 5 | `price_per_100kcal` | Giá trên 100 kcal, 2 chữ số thập phân, NaN khi thiếu calo hoặc calo bằng 0 |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (18/18 dòng)

| item_id | item_name | price | price_with_tax | price_per_100kcal |
|---|---|---|---|---|
| 1 | Caffe Latte | 4.1 | 4.43 | 2.16 |
| 2 | DECAF LATTE | 4.6 | 4.97 | NaN |
| 3 | Chocolate Cookie | 2.9 | 3.13 | NaN |
| 4 | Pumpkin Spice Latte | 6.5 | 7.02 | 1.59 |
| 5 | Americano | 4.5 | 4.86 | 30 |
| 6 | Gingerbread Latte | 6.5 | 7.02 | 1.44 |
| 7 | Banana Bread | 3.5 | 3.78 | 0.88 |
| 8 | Nitro Cold Brew | 5.4 | 5.83 | NaN |
| 9 | Peppermint Mocha | 7.2 | 7.78 | 1.38 |
| 10 | Cherry Blossom Latte | 6.9 | 7.45 | 2.3 |
| 11 | Almond Croissant | 3.75 | 4.05 | 0.8 |
| 12 | Ham Cheese Toastie | 4.85 | 5.24 | 97 |
| 13 | Mango Tea Frappe | 4.85 | 5.24 | 0.88 |
| 14 | CHERRY BLOSSOM LATTE | 5.35 | 5.78 | 1.08 |
| 15 | Mango Tea Frappe | 5.2 | 5.62 | 0.95 |
| 16 | Jasmine Green Tea | 3.75 | 4.05 | 1.21 |
| 17 | chai latte | 3.15 | 3.4 | 1.97 |
| 18 | Lemon Ginger Tea | 4.75 | 5.13 | 1.22 |

## Ghi chú

- `inf` (vô cực) không phải đáp án hợp lệ: bộ chấm mong đợi NaN ở chỗ tỉ số không xác định.
- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
