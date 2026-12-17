# Bảng tổng kết kinh doanh hằng tháng (MBR)

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Buổi tổng kết tháng của CEO cần mỗi tháng đặt hàng một dòng với các KPI tăng trưởng và cơ cấu khách.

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

- `month` = tháng đặt `'YYYY-MM'`.
- `revenue` (2 chữ số thập phân), `orders`, `customers` (khác nhau), `aov` = revenue / orders (2 chữ số thập phân).
- `new_customers` = khách có **đơn đầu tiên** rơi vào tháng đó; `returning_customers` = `customers - new_customers`.
- `revenue_growth_pct` = thay đổi doanh thu so với tháng trước, tính bằng % (1 chữ số thập phân, thiếu ở tháng đầu).
- Trả về `month`, `revenue`, `orders`, `customers`, `new_customers`, `returning_customers`, `aov`, `revenue_growth_pct`, sắp theo `month`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | 'YYYY-MM' |
| 2 | `revenue` | Doanh thu |
| 3 | `orders` | Số đơn |
| 4 | `customers` | Số khách mua |
| 5 | `new_customers` | Khách mua lần đầu |
| 6 | `returning_customers` | Khách mua lại |
| 7 | `aov` | Giá trị đơn trung bình |
| 8 | `revenue_growth_pct` | Thay đổi doanh thu so với tháng trước % |

**Sắp xếp:** `month` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| month | revenue | orders | customers | new_customers | returning_customers | aov | revenue_growth_pct |
|---|---|---|---|---|---|---|---|
| 2026-02 | 170.99 | 4 | 4 | 4 | 0 | 42.75 | NaN |
| 2026-03 | 462.78 | 8 | 7 | 3 | 4 | 57.85 | 170.6 |
| 2026-04 | 262.77 | 6 | 5 | 1 | 4 | 43.8 | -43.2 |
| 2026-05 | 149.96 | 4 | 4 | 3 | 1 | 37.49 | -42.9 |
| 2026-06 | 813.67 | 7 | 5 | 1 | 4 | 116.24 | 442.6 |
| 2026-07 | 124.52 | 4 | 3 | 0 | 3 | 31.13 | -84.7 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
