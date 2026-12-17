# Mọi nội dung kèm tổng phút xem (kể cả 0 phút)

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Buổi rà soát danh mục cần mọi nội dung, kể cả nội dung không ai xem.

Bài này chỉ dùng các bảng `titles`, `watch_sessions`.

## Dữ liệu

**`titles`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `title_id` | int | Mã nội dung (duy nhất) |
| `title_name` | str | Tên nội dung |
| `genre` | str | Thể loại |
| `release_year` | int | Năm phát hành |
| `content_type` | str | `'Movie'` hoặc `'Series'` |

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
def solve(titles, watch_sessions):
    ...
```

## Yêu cầu

- `total_minutes` = tổng `minutes_watched` theo nội dung; **0** với nội dung không có phiên xem.
- `sessions` = số phiên xem; **0** khi không có.
- Bỏ qua phiên của nội dung đã bị gỡ.
- Trả về `title_id`, `title_name`, `sessions`, `total_minutes` (đều là số nguyên), sắp theo `total_minutes` từ cao xuống thấp, rồi `title_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `title_id` | Mã nội dung |
| 2 | `title_name` | Tên nội dung |
| 3 | `sessions` | Số phiên xem |
| 4 | `total_minutes` | Tổng phút xem |

**Sắp xếp:** `total_minutes` giảm dần, rồi `title_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| title_id | title_name | sessions | total_minutes |
|---|---|---|---|
| 7 | Saigon Run | 8 | 314 |
| 1 | Silent Harbor | 7 | 273 |
| 5 | Midnight Pho | 3 | 210 |
| 3 | The Last Ferry | 3 | 77 |
| 4 | Rice Field Dreams | 3 | 77 |
| 2 | Neon Monsoon | 1 | 70 |
| 6 | Paper Lanterns | 0 | 0 |
| 8 | Cloud Atlas Bay | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
