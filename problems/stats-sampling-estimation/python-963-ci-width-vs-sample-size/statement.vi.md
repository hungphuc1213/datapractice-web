# Mẫu càng lớn, khoảng tin cậy càng hẹp

> Chủ đề: **Chọn mẫu & ước lượng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Để cho team thấy vì sao thử nghiệm với 25 đơn là chưa đủ, hãy so khoảng tin cậy 95% của AOV ở ba cỡ mẫu lấy từ cùng một nhật ký đơn hàng của **BeanBox** (hư cấu).

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn (các dòng chưa được sắp) |
| `amount` | float | Giá trị đơn (nghìn đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Các mẫu: **25** đơn đầu, **100** đơn đầu, và **toàn bộ** đơn, lấy theo `order_id` tăng dần (các dòng đang bị xáo trộn, hãy sắp trước).
- Với mỗi mẫu: `mean` và `ci_width` = 2 × 1.96 × sd / √n, với sd mẫu (n − 1) của chính mẫu đó.
- Làm tròn `mean` và `ci_width` **2 chữ số thập phân**; mỗi mẫu một dòng, `sample_size` tăng dần.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sample_size` | Số đơn trong mẫu |
| 2 | `mean` | Giá trị đơn trung bình, 2 chữ số |
| 3 | `ci_width` | Độ rộng toàn phần của khoảng tin cậy 95%, 2 chữ số |

**Sắp xếp:** `sample_size` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| sample_size | mean | ci_width |
|---|---|---|
| 25 | 303.88 | 110.1 |
| 100 | 286.64 | 57.42 |
| 140 | 304.84 | 54.31 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
