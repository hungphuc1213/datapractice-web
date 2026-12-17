# Phễu chuyển đổi website

> Chủ đề: **Case study kinh doanh: EDA, cohort & RFM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bloomly**, một tiệm hoa trực tuyến (hư cấu) ở Việt Nam bán bó hoa và hộp hoa đăng ký theo tháng. `customers` chứa tài khoản, `orders` các đơn mua và `events` dữ liệu theo dõi website. Bộ phận sản phẩm muốn phễu view_product → add_to_cart → begin_checkout → purchase.

Bài này chỉ dùng bảng `events`.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người truy cập = `customers.customer_id` |
| `event_name` | str | `'view_product'`, `'add_to_cart'`, `'begin_checkout'` hoặc `'purchase'` |
| `event_time` | datetime64 | Thời điểm sự kiện (một người có thể lặp lại sự kiện) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(events):
    ...
```

## Yêu cầu

- `users` = số người dùng **khác nhau** có sự kiện ở mỗi bước (lặp lại chỉ tính một lần; người dùng vẫn được tính ở một bước dù tracking bỏ sót bước trước).
- `pct_of_first` = users / users ở `view_product` * 100; `pct_of_prev` = users / users ở bước trước * 100 (thiếu ở bước đầu). Cả hai 1 chữ số thập phân.
- Trả về `step` (tên sự kiện), `users`, `pct_of_first`, `pct_of_prev`, theo thứ tự phễu.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step` | Tên sự kiện |
| 2 | `users` | Số người dùng khác nhau |
| 3 | `pct_of_first` | % so với bước đầu |
| 4 | `pct_of_prev` | % so với bước trước |

**Sắp xếp:** Theo thứ tự phễu. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| step | users | pct_of_first | pct_of_prev |
|---|---|---|---|
| view_product | 18 | 100 | NaN |
| add_to_cart | 14 | 77.8 | 77.8 |
| begin_checkout | 13 | 72.2 | 92.9 |
| purchase | 12 | 66.7 | 92.3 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
