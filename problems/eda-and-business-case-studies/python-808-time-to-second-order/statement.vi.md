# Thời gian đến đơn hàng thứ hai

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Một chỉ số trung thành quan trọng là khách mất bao nhiêu ngày để đặt đơn thứ hai.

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

- Sắp các đơn của mỗi khách theo `order_date`, rồi `order_id`.
- `days_to_second` = số ngày giữa đơn thứ 1 và đơn thứ 2; chỉ khách có ít nhất 2 đơn.
- `bucket`: `'0-14'` (<= 14 ngày), `'15-30'` (<= 30), `'31+'`.
- Trả về `customer_id`, `first_order`, `second_order` (`'YYYY-MM-DD'`), `days_to_second`, `bucket`, sắp theo `customer_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | Khách hàng |
| 2 | `first_order` | Ngày đơn thứ 1 |
| 3 | `second_order` | Ngày đơn thứ 2 |
| 4 | `days_to_second` | Số ngày giữa hai đơn |
| 5 | `bucket` | '0-14' / '15-30' / '31+' |

**Sắp xếp:** `customer_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| customer_id | first_order | second_order | days_to_second | bucket |
|---|---|---|---|---|
| 500 | 2026-06-30 | 2026-07-25 | 25 | 15-30 |
| 501 | 2026-03-03 | 2026-03-30 | 27 | 15-30 |
| 502 | 2026-02-22 | 2026-03-10 | 16 | 15-30 |
| 506 | 2026-05-06 | 2026-06-04 | 29 | 15-30 |
| 507 | 2026-02-09 | 2026-03-14 | 33 | 31+ |
| 513 | 2026-03-01 | 2026-04-10 | 40 | 31+ |
| 514 | 2026-02-22 | 2026-03-08 | 14 | 0-14 |
| 515 | 2026-05-12 | 2026-06-01 | 20 | 15-30 |
| 517 | 2026-02-25 | 2026-03-21 | 24 | 15-30 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
