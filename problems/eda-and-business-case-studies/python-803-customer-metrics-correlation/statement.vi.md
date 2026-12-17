# Tương quan giữa các chỉ số khách hàng

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Khách đặt hàng thường xuyên hơn có chi tiêu nhiều hơn mỗi đơn không?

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

- Theo khách có đơn: `orders` = số đơn, `avg_amount` = giá trị trung bình, `total_spend` = tổng chi tiêu.
- Ma trận tương quan Pearson của ba cột này (`DataFrame.corr()`), làm tròn **3 chữ số thập phân**.
- Trả về ma trận với cột đầu `metric` (tên dòng) rồi đến `orders`, `avg_amount`, `total_spend`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `metric` | Chỉ số của dòng |
| 2 | `orders / avg_amount / total_spend` | Tương quan với chỉ số đó |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| metric | orders | avg_amount | total_spend |
|---|---|---|---|
| orders | 1 | -0.139 | 0.446 |
| avg_amount | -0.139 | 1 | 0.801 |
| total_spend | 0.446 | 0.801 | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
