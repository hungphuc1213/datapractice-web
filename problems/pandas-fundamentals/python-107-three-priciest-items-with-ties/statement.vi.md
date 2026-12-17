# Top 3 món đắt nhất (tính cả đồng hạng)

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Cho banner *món cao cấp*, nhóm muốn 3 món đắt nhất. Nếu có món khác cùng giá đúng bằng món ở vị trí thứ 3, món đó cũng được lên banner.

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

- Sắp các món theo giá từ cao xuống thấp và lấy **3 món đầu tiên**; giữ thêm mọi món khác có giá **bằng đúng giá của món thứ 3** (`nlargest(3, 'price', keep='all')`).
- Đếm theo từng món: hai món cùng giá cao nhất chiếm vị trí 1 và 2 (không phải '3 mức giá khác nhau').
- Trả về `item_id`, `item_name`, `price`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `item_name` | Tên món |
| 3 | `price` | Giá |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| item_id | item_name | price |
|---|---|---|
| 9 | Peppermint Mocha | 7.2 |
| 10 | Cherry Blossom Latte | 6.9 |
| 4 | Pumpkin Spice Latte | 6.5 |
| 6 | Gingerbread Latte | 6.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
