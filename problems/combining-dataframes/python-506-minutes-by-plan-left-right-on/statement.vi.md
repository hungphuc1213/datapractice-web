# Số phút xem theo gói và quốc gia

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Bộ phận sản phẩm so sánh mức độ tương tác giữa các gói và quốc gia.

Bài này chỉ dùng các bảng `watch_sessions`, `users`.

## Dữ liệu

**`watch_sessions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `session_id` | int | Mã phiên xem (duy nhất) |
| `user_id` | int | Người xem (`users.user_id`) |
| `title_id` | int | Nội dung đã xem (`titles.title_id`). Một vài phiên trỏ tới nội dung đã bị gỡ khỏi danh mục |
| `watch_date` | datetime64 | Ngày xem |
| `minutes_watched` | int | Số phút đã xem |
| `device` | str | `'TV'`, `'Mobile'`, `'Web'` hoặc `'Tablet'` |

**`users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Mã người dùng (duy nhất) |
| `country` | str | Mã quốc gia, ví dụ `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Ngày đăng ký |
| `plan` | str | `'Basic'`, `'Standard'` hoặc `'Premium'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(watch_sessions, users):
    ...
```

## Yêu cầu

- Merge mỗi phiên xem với người dùng của nó (`validate='many_to_one'`: mỗi phiên có một người dùng).
- Theo `plan` và `country`: `viewers` = số người dùng khác nhau có ít nhất một phiên, `minutes` = tổng số phút, `minutes_per_viewer` = `minutes / viewers` làm tròn **1 chữ số thập phân**.
- Trả về `plan`, `country`, `viewers`, `minutes`, `minutes_per_viewer`, sắp theo `plan`, rồi `country`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `plan` | Gói |
| 2 | `country` | Quốc gia |
| 3 | `viewers` | Số người xem khác nhau |
| 4 | `minutes` | Tổng phút |
| 5 | `minutes_per_viewer` | Số phút trên mỗi người xem, 1 chữ số thập phân |

**Sắp xếp:** `plan`, rồi `country`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| plan | country | viewers | minutes | minutes_per_viewer |
|---|---|---|---|---|
| Basic | TH | 1 | 25 | 25 |
| Premium | VN | 1 | 130 | 130 |
| Standard | ID | 1 | 245 | 245 |
| Standard | PH | 2 | 354 | 177 |
| Standard | TH | 3 | 377 | 125.7 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
