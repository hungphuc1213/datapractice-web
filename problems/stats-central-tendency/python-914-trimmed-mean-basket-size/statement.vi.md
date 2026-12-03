# Trimmed mean giá trị giỏ hàng theo cửa hàng

> Chủ đề: **Xu hướng trung tâm** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **MartGo** (hư cấu). Vài đơn doanh nghiệp trị giá hàng triệu nằm lẫn trong các giỏ hàng bình thường, khiến mean giỏ hàng của từng cửa hàng nhảy lung tung. Trưởng vận hành cần một giá trị điển hình mà vẫn dùng phần lớn đơn.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `store` | str | Mã cửa hàng |
| `basket_k` | int | Giá trị giỏ hàng (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Mỗi `store` một dòng.
- `mean_k` = mean của `basket_k`; `median_k` = median.
- `trimmed_mean_k` = trimmed mean 10%: sắp xếp giá trị của cửa hàng, bỏ `k = int(n × 0.1)` giá trị ở **mỗi** đầu, lấy trung bình phần còn lại.
- Làm tròn mọi số **1 chữ số thập phân**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `mean_k` | Mean |
| 3 | `median_k` | Median |
| 4 | `trimmed_mean_k` | Trimmed mean 10% |

**Sắp xếp:** `store` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| store | mean_k | median_k | trimmed_mean_k |
|---|---|---|---|
| Q1 | 309.8 | 172 | 214.8 |
| Q3 | 288.3 | 162 | 162.6 |
| Q7 | 451.3 | 166.5 | 353.8 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
