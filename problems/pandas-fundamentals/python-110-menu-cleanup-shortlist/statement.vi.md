# Danh sách rút gọn menu

> Chủ đề: **pandas cơ bản: chọn, lọc & sắp xếp** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BrewHaven**, một chuỗi bốn quán cà phê (hư cấu). Bảng `menu_items` là thực đơn, còn `orders` lưu mỗi món được gọi một dòng. Menu đang quá dài. Nhóm sản phẩm xem lại các món thường (không theo mùa) có calo cao, hoặc món bánh chưa biết calo.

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

- Chỉ các món có `is_seasonal == False`.
- `reason = 'High calories'` khi `calories > 400`.
- `reason = 'Unknown calories'` khi `calories` bị thiếu **và** `category == 'Bakery'`.
- Món không khớp quy tắc nào thì không được trả về.
- Trả về `item_id`, `item_name`, `category`, `calories`, `reason`, sắp theo `reason` A→Z, rồi `price` từ cao xuống thấp, rồi `item_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `item_id` | Mã món |
| 2 | `item_name` | Tên món |
| 3 | `category` | Nhóm món |
| 4 | `calories` | Calo (NaN khi chưa biết) |
| 5 | `reason` | 'High calories' / 'Unknown calories' |

**Sắp xếp:** `reason` tăng dần, `price` giảm dần, `item_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| item_id | item_name | category | calories | reason |
|---|---|---|---|---|
| 11 | Almond Croissant | Bakery | 470 | High calories |
| 3 | Chocolate Cookie | Bakery | NaN | Unknown calories |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
