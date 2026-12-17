# Khách đăng ký định kỳ và khách mua lẻ

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Hộp hoa đăng ký có đáng đẩy mạnh không? So sánh khách từng mua gói đăng ký với những khách còn lại.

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

- `segment` theo khách: `'Subscriber'` khi **bất kỳ** đơn nào của họ có `is_subscription == True`, ngược lại `'One-off'`.
- Theo phân khúc: `customers`, `avg_orders` (số đơn mỗi khách, 2 chữ số thập phân), `avg_spend` (tổng chi tiêu mỗi khách, 2 chữ số thập phân), `median_spend` (trung vị chi tiêu theo khách, 2 chữ số thập phân).
- Trả về `segment`, `customers`, `avg_orders`, `avg_spend`, `median_spend`, sắp theo `segment`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `segment` | 'One-off' / 'Subscriber' |
| 2 | `customers` | Số khách |
| 3 | `avg_orders` | Số đơn mỗi khách |
| 4 | `avg_spend` | Chi tiêu trung bình mỗi khách |
| 5 | `median_spend` | Trung vị chi tiêu mỗi khách |

**Sắp xếp:** `segment` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| segment | customers | avg_orders | avg_spend | median_spend |
|---|---|---|---|---|
| One-off | 9 | 3.11 | 143.63 | 140.79 |
| Subscriber | 3 | 1.67 | 230.67 | 154 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
