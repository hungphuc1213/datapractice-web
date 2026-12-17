# Rating của nội dung so với rating trung bình thể loại

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Biên tập viên muốn biết một nội dung được chấm cao hay thấp hơn thể loại của nó.

Bài này chỉ dùng các bảng `ratings`, `titles`.

## Dữ liệu

**`ratings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `title_id` | int | Nội dung |
| `rating` | int | Số sao 1-5. Mỗi người chấm một nội dung tối đa một lần |
| `rated_at` | datetime64 | Ngày chấm |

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
def solve(ratings, titles):
    ...
```

## Yêu cầu

- `avg` theo nội dung = điểm trung bình của nội dung; theo thể loại = trung bình của **mọi đánh giá** thuộc các nội dung trong thể loại đó.
- Merge hai kết quả để mỗi nội dung có đánh giá mang `avg_title` và `avg_genre` (dùng `suffixes=('_title', '_genre')` trên cột tên `avg`).
- `diff` = `avg_title - avg_genre`. Làm tròn cả ba **2 chữ số thập phân** (tính `diff` từ giá trị chưa làm tròn).
- Trả về `title_id`, `title_name`, `genre`, `avg_title`, `avg_genre`, `diff` cho nội dung có ít nhất một đánh giá, sắp theo `diff` từ cao xuống thấp, rồi `title_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `title_id` | Mã nội dung |
| 2 | `title_name` | Tên |
| 3 | `genre` | Thể loại |
| 4 | `avg_title` | Điểm trung bình của nội dung |
| 5 | `avg_genre` | Điểm trung bình của thể loại |
| 6 | `diff` | Nội dung trừ thể loại |

**Sắp xếp:** `diff` giảm dần, rồi `title_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| title_id | title_name | genre | avg_title | avg_genre | diff |
|---|---|---|---|---|---|
| 2 | Neon Monsoon | Action | 4 | 2.75 | 1.25 |
| 8 | Cloud Atlas Bay | Drama | 4 | 3.6 | 0.4 |
| 4 | Rice Field Dreams | Thriller | 4 | 4 | 0 |
| 7 | Saigon Run | Documentary | 3 | 3 | 0 |
| 3 | The Last Ferry | Action | 2.33 | 2.75 | -0.42 |
| 1 | Silent Harbor | Drama | 3 | 3.6 | -0.6 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
