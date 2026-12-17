# Người dùng chưa từng xem (anti-join)

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Marketing vòng đời muốn danh sách thuê bao chưa có phiên xem nào.

Bài này chỉ dùng các bảng `users`, `watch_sessions`.

## Dữ liệu

**`users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Mã người dùng (duy nhất) |
| `country` | str | Mã quốc gia, ví dụ `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Ngày đăng ký |
| `plan` | str | `'Basic'`, `'Standard'` hoặc `'Premium'` |

**`watch_sessions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `session_id` | int | Mã phiên xem (duy nhất) |
| `user_id` | int | Người xem (`users.user_id`) |
| `title_id` | int | Nội dung đã xem (`titles.title_id`). Một vài phiên trỏ tới nội dung đã bị gỡ khỏi danh mục |
| `watch_date` | datetime64 | Ngày xem |
| `minutes_watched` | int | Số phút đã xem |
| `device` | str | `'TV'`, `'Mobile'`, `'Web'` hoặc `'Tablet'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(users, watch_sessions):
    ...
```

## Yêu cầu

- Người dùng không bao giờ xuất hiện trong `watch_sessions`.
- Dùng `merge(..., how='left', indicator=True)` và giữ `_merge == 'left_only'` (hoặc cách tương đương).
- Trả về `user_id`, `country`, `plan` (mỗi người một dòng).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `user_id` | Người dùng |
| 2 | `country` | Quốc gia |
| 3 | `plan` | Gói |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| user_id | country | plan |
|---|---|---|
| 103 | ID | Standard |
| 107 | VN | Basic |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
