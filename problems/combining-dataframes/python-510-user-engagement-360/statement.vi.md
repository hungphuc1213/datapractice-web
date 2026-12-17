# Bảng tương tác 360° của người dùng

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. CRM muốn mỗi thuê bao một dòng, kết hợp hành vi xem và chấm điểm.

Bài này chỉ dùng các bảng `users`, `watch_sessions`, `ratings`.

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

**`ratings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `title_id` | int | Nội dung |
| `rating` | int | Số sao 1-5. Mỗi người chấm một nội dung tối đa một lần |
| `rated_at` | datetime64 | Ngày chấm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(users, watch_sessions, ratings):
    ...
```

## Yêu cầu

- Mỗi người dùng xuất hiện một lần.
- `sessions`, `minutes` từ `watch_sessions` (0 khi không có); `ratings_given` = số lần chấm, `avg_rating` = điểm trung bình làm tròn **2 chữ số thập phân** (thiếu khi không chấm).
- `segment`: `'Inactive'` khi `sessions == 0`; `'Critic'` khi `ratings_given >= 3`; `'Binger'` khi `minutes >= 300`; còn lại `'Casual'` (khớp đầu tiên được chọn).
- Trả về `user_id`, `plan`, `sessions`, `minutes`, `ratings_given`, `avg_rating`, `segment`, sắp theo `user_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `user_id` | Người dùng |
| 2 | `plan` | Gói |
| 3 | `sessions` | Số phiên |
| 4 | `minutes` | Số phút |
| 5 | `ratings_given` | Số lần chấm |
| 6 | `avg_rating` | Số sao trung bình (NaN khi không có) |
| 7 | `segment` | Phân khúc |

**Sắp xếp:** `user_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| user_id | plan | sessions | minutes | ratings_given | avg_rating | segment |
|---|---|---|---|---|---|---|
| 100 | Basic | 1 | 25 | 0 | NaN | Casual |
| 101 | Standard | 3 | 29 | 3 | 4.33 | Critic |
| 102 | Standard | 5 | 131 | 2 | 4 | Casual |
| 103 | Standard | 0 | 0 | 1 | 1 | Inactive |
| 104 | Standard | 4 | 245 | 4 | 3 | Critic |
| 105 | Standard | 6 | 247 | 1 | 1 | Casual |
| 106 | Standard | 4 | 217 | 0 | NaN | Casual |
| 107 | Basic | 0 | 0 | 1 | 4 | Inactive |
| 108 | Standard | 2 | 107 | 0 | NaN | Casual |
| 109 | Premium | 1 | 130 | 2 | 3.5 | Casual |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
