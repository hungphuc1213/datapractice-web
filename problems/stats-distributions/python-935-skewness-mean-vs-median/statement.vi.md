# Đọc hình dạng phân phối: mean so với median theo ngành hàng

> Chủ đề: **Phân phối** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopHub** (hư cấu). Trước khi chọn mean hay median cho từng ngành hàng trong báo cáo tháng, hãy gắn nhãn hình dạng phân phối giá trị đơn bằng một quy tắc nhanh.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `category` | str | Ngành hàng |
| `amount_k` | int | Giá trị đơn (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Mỗi `category` một dòng với `mean_k` và `median_k` (**1 chữ số**).
- `shape` theo tỷ số mean / median chưa làm tròn: `'right-skewed'` nếu > 1.05, `'left-skewed'` nếu < 0.95, ngược lại `'symmetric'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | Ngành hàng |
| 2 | `mean_k` | Mean |
| 3 | `median_k` | Median |
| 4 | `shape` | Nhãn hình dạng |

**Sắp xếp:** `category` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| category | mean_k | median_k | shape |
|---|---|---|---|
| Beauty | 811.7 | 852 | symmetric |
| Books | 304.3 | 278 | right-skewed |
| Electronics | 503.3 | 496 | symmetric |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
