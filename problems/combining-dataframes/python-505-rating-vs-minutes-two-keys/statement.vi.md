# Rating so với thời gian xem (join hai khóa)

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Người chấm điểm cao có xem lâu hơn không? So sánh mỗi đánh giá với số phút người đó xem nội dung đó.

Bài này chỉ dùng các bảng `watch_sessions`, `ratings`.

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
def solve(watch_sessions, ratings):
    ...
```

## Yêu cầu

- Theo (`user_id`, `title_id`): `minutes` = tổng số phút đã xem.
- Merge vào `ratings` theo **cả hai** khóa; đánh giá không có lượt xem được `minutes = 0`.
- Trả về `user_id`, `title_id`, `rating`, `minutes` (số nguyên).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `user_id` | Người dùng |
| 2 | `title_id` | Nội dung |
| 3 | `rating` | Số sao |
| 4 | `minutes` | Số phút người này xem nội dung này |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (14/14 dòng)

| user_id | title_id | rating | minutes |
|---|---|---|---|
| 109 | 2 | 4 | 0 |
| 104 | 3 | 3 | 65 |
| 101 | 8 | 5 | 0 |
| 104 | 8 | 3 | 0 |
| 104 | 1 | 5 | 0 |
| 102 | 4 | 5 | 40 |
| 109 | 7 | 3 | 0 |
| 104 | 7 | 1 | 0 |
| 103 | 3 | 1 | 0 |
| 105 | 1 | 1 | 52 |
| 101 | 7 | 5 | 5 |
| 102 | 3 | 3 | 0 |
| 107 | 8 | 4 | 0 |
| 101 | 4 | 3 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
