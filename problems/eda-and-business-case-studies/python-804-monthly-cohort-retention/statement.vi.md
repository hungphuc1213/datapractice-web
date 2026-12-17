# Ma trận retention theo cohort tháng

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Bộ phận tăng trưởng muốn bảng cohort: khách nhóm theo tháng của **đơn đầu tiên**, và tỉ lệ còn đặt hàng ở các tháng sau.

Bài này chỉ dùng các bảng `orders`, `customers`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn (duy nhất) |
| `customer_id` | int | Khách hàng (`customers.customer_id`) |
| `order_date` | datetime64 | Ngày đặt |
| `amount_usd` | float | Giá trị đơn (USD) |
| `is_subscription` | bool | `True` với hộp hoa đăng ký theo tháng |

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Mã khách hàng (duy nhất) |
| `signup_date` | datetime64 | Ngày tạo tài khoản |
| `acquisition_channel` | str | `'Organic'`, `'Facebook Ads'`, `'TikTok'`, `'Referral'` hoặc `'Google Ads'` |
| `city` | str | Thành phố |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(orders, customers):
    ...
```

## Yêu cầu

- `cohort` = tháng của đơn đầu tiên của khách (`'YYYY-MM'`); `month_index` = số tháng giữa tháng cohort và tháng đặt (0 cho tháng đầu).
- Số khách hoạt động theo cohort và month_index = số khách **khác nhau** có ít nhất một đơn.
- `retention` = số hoạt động / số hoạt động ở month_index 0, tính bằng phần trăm làm tròn **1 chữ số thập phân**.
- Trả về bảng rộng: `cohort`, rồi các cột `m0`, `m1`, … đến chỉ số lớn nhất trong dữ liệu; tổ hợp thiếu → **0.0**. Sắp theo `cohort`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort` | Tháng đơn đầu tiên |
| 2 | `m0, m1, …` | Tỉ lệ giữ chân % ở tháng thứ k sau đơn đầu |

**Sắp xếp:** `cohort` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| cohort | m0 | m1 | m2 | m3 | m4 | m5 |
|---|---|---|---|---|---|---|
| 2026-02 | 100 | 100 | 75 | 25 | 25 | 25 |
| 2026-03 | 100 | 33.3 | 0 | 33.3 | 0 | 0 |
| 2026-04 | 100 | 0 | 0 | 0 | 0 | 0 |
| 2026-05 | 100 | 66.7 | 33.3 | 0 | 0 | 0 |
| 2026-06 | 100 | 100 | 0 | 0 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
