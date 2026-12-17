# Bổ sung dữ liệu gói còn thiếu (combine_first)

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Bản xuất CRM về thể loại yêu thích của người dùng chưa đầy đủ. Chỗ bị thiếu, hãy dùng thể loại của nội dung người dùng chấm điểm cao nhất.

Bài này chỉ dùng các bảng `users`, `ratings`, `titles`.

## Dữ liệu

**`users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Mã người dùng (duy nhất) |
| `country` | str | Mã quốc gia, ví dụ `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Ngày đăng ký |
| `plan` | str | `'Basic'`, `'Standard'` hoặc `'Premium'` |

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
def solve(users, ratings, titles):
    ...
```

## Yêu cầu

- Giá trị CRM: người dùng có `user_id` **chẵn** có `crm_genre = 'Drama'`, người lẻ không có (tự tạo cột này: `np.where(users['user_id'] % 2 == 0, 'Drama', None)`).
- Phương án dự phòng: với mỗi người dùng, thể loại của nội dung họ chấm cao nhất (bằng nhau: `title_id` nhỏ nhất). Thể loại lấy từ bảng `titles`, bảng này cũng được truyền vào `solve`.
- `favourite_genre` = giá trị CRM, hoặc giá trị dự phòng khi CRM bị thiếu (`combine_first` trên các Series có index là `user_id`); người không có cả hai vẫn là thiếu.
- Trả về mọi người dùng với `user_id`, `favourite_genre`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `user_id` | Người dùng |
| 2 | `favourite_genre` | Thể loại CRM, nếu không thì thể loại được chấm cao nhất, nếu không thì NaN |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| user_id | favourite_genre |
|---|---|
| 100 | Drama |
| 101 | Documentary |
| 102 | Drama |
| 103 | Action |
| 104 | Drama |
| 105 | Drama |
| 106 | Drama |
| 107 | Drama |
| 108 | Drama |
| 109 | Action |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
