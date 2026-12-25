# Time to value: bao lâu thì thấy giá trị?

> Chủ đề: **Activation và mức độ sử dụng** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Người dùng mới hiểu được Nodara khi mở báo cáo đầu tiên. Việc đó mất bao lâu, và bao nhiêu người không bao giờ đi tới bước này?

## Dữ liệu

**`signups`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `company_size` | str | `1-10`, `11-50` hoặc `51+` |
| `signed_up_at` | datetime64 | Thời điểm đăng ký |

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `event` | str | `login` hoặc `first_report`; một sự kiện có thể bị ghi nhiều lần |
| `event_at` | datetime64 | Thời điểm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(signups, events):
    ...
```

## Yêu cầu

- Time to value = số giờ từ lúc đăng ký đến `first_report` **sớm nhất**.
- `reached_pct` = số người đã xem báo cáo / tổng số người dùng × 100, 1 chữ số.
- `median_hours` = trung vị của những người đã tới bước này, 1 chữ số.
- `within_24h_pct` = số người xem báo cáo trong 24 giờ / **tất cả** người dùng × 100, 1 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `company_size` | Quy mô công ty |
| 2 | `users` | Số đăng ký |
| 3 | `reached_pct` | Tỷ lệ người tới được bước này |
| 4 | `median_hours` | Trung vị time to value (giờ) |
| 5 | `within_24h_pct` | Tỷ lệ trong vòng một ngày |

**Sắp xếp:** `company_size`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| company_size | users | reached_pct | median_hours | within_24h_pct |
|---|---|---|---|---|
| 1-10 | 23 | 82.6 | 3.3 | 78.3 |
| 11-50 | 15 | 60 | 17.4 | 53.3 |
| 51+ | 10 | 90 | 30.2 | 40 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
