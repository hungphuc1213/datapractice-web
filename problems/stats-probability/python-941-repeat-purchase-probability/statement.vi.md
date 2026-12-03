# Xác suất khách hàng mua lại

> Chủ đề: **Xác suất cơ bản** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**PetPal** (hư cấu) muốn một ước lượng đơn giản: nếu chọn ngẫu nhiên một khách hàng, xác suất người đó đặt hàng nhiều hơn một lần trong quý là bao nhiêu?

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn |
| `customer_id` | int | Mã khách hàng |
| `order_date` | datetime64 | Ngày đặt |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- `customers` = số khách hàng khác nhau.
- `repeat_customers` = số khách có **từ 2 đơn trở lên**.
- `repeat_rate` = repeat_customers / customers, làm tròn **4 chữ số thập phân**. Trả về một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customers` | Số khách hàng khác nhau |
| 2 | `repeat_customers` | Số khách có từ 2 đơn |
| 3 | `repeat_rate` | Xác suất là khách mua lại, 4 chữ số |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| customers | repeat_customers | repeat_rate |
|---|---|---|
| 20 | 9 | 0.45 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
