# Đơn hàng outlier theo quy tắc IQR

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Tài chính hỏi đơn nào bất thường trước khi chốt sổ tháng.

Bài này chỉ dùng bảng `orders`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn (duy nhất) |
| `customer_id` | int | Khách hàng (`customers.customer_id`) |
| `order_date` | datetime64 | Ngày đặt |
| `amount_usd` | float | Giá trị đơn (USD) |
| `is_subscription` | bool | `True` với hộp hoa đăng ký theo tháng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders):
    ...
```

## Yêu cầu

- Q1, Q3 = phân vị 25 và 75 của `amount_usd` (nội suy mặc định của pandas); IQR = Q3 - Q1.
- Một đơn là ngoại lai khi `amount_usd < Q1 - 1.5*IQR` hoặc `amount_usd > Q3 + 1.5*IQR`.
- Trả về các đơn ngoại lai với `order_id`, `customer_id`, `amount_usd`, `side` (`'low'` hoặc `'high'`), sắp theo `amount_usd` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | Mã đơn |
| 2 | `customer_id` | Khách hàng |
| 3 | `amount_usd` | Giá trị |
| 4 | `side` | 'low' hoặc 'high' |

**Sắp xếp:** `amount_usd` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| order_id | customer_id | amount_usd | side |
|---|---|---|---|
| 1 | 500 | 480 | high |
| 3 | 501 | 125 | high |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
