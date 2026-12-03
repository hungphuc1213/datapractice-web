# Phương thức thanh toán phổ biến nhất và rating điển hình theo vùng

> Chủ đề: **Xu hướng trung tâm** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **PayLink** (hư cấu). Với mỗi vùng, team sản phẩm hỏi: phương thức thanh toán nào được dùng nhiều nhất, và một khách hàng điển hình chấm rating bao nhiêu? Không thể lấy mean của phương thức thanh toán, còn thang 1-5 nên tóm tắt bằng median.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Đơn hàng |
| `region` | str | Vùng |
| `payment` | str | Phương thức thanh toán |
| `rating` | int | Rating 1-5 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Mỗi `region` một dòng.
- `top_payment` = mode của `payment`; nếu nhiều phương thức bằng nhau, lấy phương thức **đứng đầu theo bảng chữ cái**.
- `top_share_pct` = tỷ trọng đơn của vùng thanh toán bằng `top_payment`, tính theo %, **1 chữ số thập phân**.
- `median_rating` = median của `rating` (số thực, ví dụ 4.0 hoặc 4.5).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Vùng |
| 2 | `top_payment` | Mode của phương thức thanh toán |
| 3 | `top_share_pct` | Tỷ trọng của mode (%) |
| 4 | `median_rating` | Median rating |

**Sắp xếp:** `region` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| region | top_payment | top_share_pct | median_rating |
|---|---|---|---|
| Central | Card | 37.5 | 4 |
| North | COD | 37.5 | 4 |
| South | Card | 37.5 | 4.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
