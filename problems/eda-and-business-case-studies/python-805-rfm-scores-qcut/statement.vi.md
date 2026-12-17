# Chấm điểm RFM bằng qcut

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. CRM chấm điểm mọi khách có đơn theo Recency, Frequency và Monetary.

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

- Ngày tham chiếu = ngày sau `order_date` mới nhất trong dữ liệu.
- `recency_days` = số ngày từ đơn cuối của khách đến ngày tham chiếu; `frequency` = số đơn; `monetary` = tổng giá trị (2 chữ số thập phân).
- Điểm 1-3 bằng `pd.qcut(x.rank(method='first'), 3, labels=[1, 2, 3])` sau khi sắp khách theo `customer_id`:
  `r_score` trên recency **âm** (gần đây hơn = cao hơn), `f_score` trên frequency, `m_score` trên monetary.
- `rfm` = ba điểm ghép thành văn bản, ví dụ `'313'`.
- Trả về `customer_id`, `recency_days`, `frequency`, `monetary`, `r_score`, `f_score`, `m_score`, `rfm`, sắp theo `customer_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | Khách hàng |
| 2 | `recency_days` | Số ngày từ đơn cuối |
| 3 | `frequency` | Số đơn |
| 4 | `monetary` | Tổng chi tiêu |
| 5 | `r_score / f_score / m_score` | 1-3 (số nguyên) |
| 6 | `rfm` | ví dụ '313' |

**Sắp xếp:** `customer_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| customer_id | recency_days | frequency | monetary | r_score | f_score | m_score | rfm |
|---|---|---|---|---|---|---|---|
| 500 | 3 | 2 | 509 | 3 | 1 | 3 | 313 |
| 501 | 120 | 2 | 154 | 1 | 2 | 3 | 123 |
| 502 | 140 | 2 | 77.52 | 1 | 2 | 1 | 121 |
| 503 | 89 | 1 | 28.56 | 2 | 1 | 1 | 211 |
| 504 | 123 | 1 | 80.48 | 1 | 1 | 1 | 111 |
| 506 | 1 | 4 | 140.79 | 3 | 3 | 2 | 332 |
| 507 | 83 | 4 | 157.99 | 2 | 3 | 3 | 233 |
| 511 | 60 | 1 | 29 | 2 | 1 | 1 | 211 |
| 513 | 55 | 4 | 111.04 | 2 | 3 | 2 | 232 |
| 514 | 23 | 6 | 403.65 | 3 | 3 | 3 | 333 |
| 515 | 38 | 3 | 149.34 | 3 | 2 | 2 | 322 |
| 517 | 115 | 3 | 143.32 | 1 | 2 | 2 | 122 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
