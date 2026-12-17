# Bổ sung thông tin nội dung vào phiên xem

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Nhóm nội dung muốn mỗi phiên xem đi kèm tên và thể loại của nội dung. Phiên xem nội dung đã bị gỡ được bỏ qua.

Bài này chỉ dùng các bảng `watch_sessions`, `titles`.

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

**`titles`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `title_id` | int | Mã nội dung (duy nhất) |
| `title_name` | str | Tên nội dung |
| `genre` | str | Thể loại |
| `release_year` | int | Năm phát hành |
| `content_type` | str | `'Movie'` hoặc `'Series'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(watch_sessions, titles):
    ...
```

## Yêu cầu

- Inner merge `watch_sessions` với `titles` theo `title_id`.
- Trả về `session_id`, `user_id`, `title_name`, `genre`, `minutes_watched`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên xem |
| 2 | `user_id` | Người xem |
| 3 | `title_name` | Tên nội dung |
| 4 | `genre` | Thể loại |
| 5 | `minutes_watched` | Số phút |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (25/25 dòng)

| session_id | user_id | title_name | genre | minutes_watched |
|---|---|---|---|---|
| 2 | 102 | Silent Harbor | Drama | 12 |
| 3 | 108 | Rice Field Dreams | Thriller | 12 |
| 4 | 105 | Saigon Run | Documentary | 5 |
| 5 | 106 | Saigon Run | Documentary | 130 |
| 6 | 102 | Silent Harbor | Drama | 55 |
| 7 | 104 | Neon Monsoon | Action | 70 |
| 8 | 102 | Rice Field Dreams | Thriller | 40 |
| 9 | 105 | Silent Harbor | Drama | 40 |
| 10 | 102 | Saigon Run | Documentary | 12 |
| 11 | 104 | The Last Ferry | Action | 25 |
| 12 | 109 | Silent Harbor | Drama | 130 |
| 13 | 106 | Midnight Pho | Comedy | 5 |
| 14 | 101 | Saigon Run | Documentary | 5 |
| 15 | 106 | Saigon Run | Documentary | 70 |
| 16 | 101 | The Last Ferry | Action | 12 |
| 17 | 105 | Saigon Run | Documentary | 55 |
| 18 | 101 | Silent Harbor | Drama | 12 |
| 19 | 105 | Silent Harbor | Drama | 12 |
| 20 | 106 | Silent Harbor | Drama | 12 |
| 21 | 105 | Rice Field Dreams | Thriller | 25 |
| 22 | 100 | Saigon Run | Documentary | 25 |
| 23 | 104 | The Last Ferry | Action | 40 |
| 24 | 102 | Saigon Run | Documentary | 12 |
| 25 | 108 | Midnight Pho | Comedy | 95 |
| 26 | 104 | Midnight Pho | Comedy | 110 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
