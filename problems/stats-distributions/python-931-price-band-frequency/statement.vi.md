# Bảng tần suất theo khoảng giá

> Chủ đề: **Phân phối** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Team ngành hàng của **HomeNest** (hư cấu) muốn có bảng tần suất phía sau biểu đồ histogram giá: bao nhiêu sản phẩm rơi vào mỗi khoảng 100 nghìn đồng.

## Dữ liệu

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product_id` | int | Mã sản phẩm |
| `price` | float | Giá (nghìn đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(products):
    ...
```

## Yêu cầu

- Các khoảng: `0-99`, `100-199`, `200-299`, `300-399`, `400-499`, `500+`. Mỗi khoảng gồm cận dưới và không gồm cận trên, nên giá đúng bằng 100 thuộc `100-199`.
- Trả về **đủ sáu khoảng theo đúng thứ tự này**, khoảng rỗng ghi 0.
- `share_pct` = số sản phẩm trong khoảng / tổng số sản phẩm × 100, làm tròn **2 chữ số thập phân**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `price_band` | Nhãn khoảng giá |
| 2 | `products` | Số sản phẩm |
| 3 | `share_pct` | Tỷ trọng trên tổng sản phẩm (%), 2 chữ số |

**Sắp xếp:** các khoảng từ rẻ nhất đến `500+`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| price_band | products | share_pct |
|---|---|---|
| 0-99 | 7 | 25 |
| 100-199 | 11 | 39.29 |
| 200-299 | 7 | 25 |
| 300-399 | 3 | 10.71 |
| 400-499 | 0 | 0 |
| 500+ | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
