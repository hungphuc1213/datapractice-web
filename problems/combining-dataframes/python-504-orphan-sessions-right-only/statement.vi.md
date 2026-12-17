# Phiên xem của nội dung đã bị gỡ

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Chất lượng dữ liệu: một số phiên xem trỏ tới nội dung không còn trong danh mục.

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

- Tìm phiên xem có `title_id` không khớp trong `titles`.
- Trả về `session_id`, `title_id`, `minutes_watched`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên xem |
| 2 | `title_id` | Mã nội dung không tồn tại |
| 3 | `minutes_watched` | Số phút |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| session_id | title_id | minutes_watched |
|---|---|---|
| 1 | 99 | 110 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
