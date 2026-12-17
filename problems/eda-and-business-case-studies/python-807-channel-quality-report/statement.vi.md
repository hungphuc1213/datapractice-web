# Chất lượng kênh acquisition

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Marketing so sánh các kênh theo chuyển đổi và giá trị, không chỉ số đăng ký.

Bài này chỉ dùng các bảng `customers`, `orders`.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Mã khách hàng (duy nhất) |
| `signup_date` | datetime64 | Ngày tạo tài khoản |
| `acquisition_channel` | str | `'Organic'`, `'Facebook Ads'`, `'TikTok'`, `'Referral'` hoặc `'Google Ads'` |
| `city` | str | Thành phố |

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
def solve(customers, orders):
    ...
```

## Yêu cầu

- Theo `acquisition_channel`: `signups` = số khách, `buyers` = số khách có ít nhất một đơn, `conversion_pct` = buyers / signups * 100 (1 chữ số thập phân),
  `revenue` = tổng giá trị đơn của kênh (2 chữ số thập phân), `revenue_per_signup` = revenue / signups (2 chữ số thập phân, từ doanh thu chưa làm tròn).
- Mọi kênh có khách đăng ký đều xuất hiện. Trả về `acquisition_channel`, `signups`, `buyers`, `conversion_pct`, `revenue`, `revenue_per_signup`, sắp theo `revenue_per_signup` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `acquisition_channel` | Kênh |
| 2 | `signups` | Số khách |
| 3 | `buyers` | Khách có đơn |
| 4 | `conversion_pct` | Buyers / signups % |
| 5 | `revenue` | Doanh thu |
| 6 | `revenue_per_signup` | Doanh thu trên mỗi khách đăng ký |

**Sắp xếp:** `revenue_per_signup` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| acquisition_channel | signups | buyers | conversion_pct | revenue | revenue_per_signup |
|---|---|---|---|---|---|
| Facebook Ads | 4 | 3 | 75 | 941.65 | 235.41 |
| Organic | 6 | 5 | 83.3 | 592.38 | 98.73 |
| Google Ads | 5 | 3 | 60 | 370.18 | 74.04 |
| Referral | 2 | 1 | 50 | 80.48 | 40.24 |
| TikTok | 1 | 0 | 0 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
