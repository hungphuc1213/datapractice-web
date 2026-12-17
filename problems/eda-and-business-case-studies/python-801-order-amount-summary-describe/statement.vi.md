# Thống kê mô tả giá trị đơn hàng

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Trước khi đào sâu, analyst khảo sát phân phối giá trị đơn hàng.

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

- Thống kê của `amount_usd`: `count`, `mean`, `std`, `min`, `p25`, `median`, `p75`, `max` (độ lệch chuẩn mẫu, mặc định của pandas).
- Trả về **mỗi thống kê một dòng** với cột `stat`, `value` (value làm tròn **2 chữ số thập phân**), theo thứ tự trên.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `stat` | Tên thống kê |
| 2 | `value` | Giá trị, 2 chữ số thập phân |

**Sắp xếp:** Theo thứ tự liệt kê ở trên. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| stat | value |
|---|---|
| count | 33 |
| mean | 60.14 |
| std | 79.32 |
| min | 18.33 |
| p25 | 29 |
| median | 39.97 |
| p75 | 65.93 |
| max | 480 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
