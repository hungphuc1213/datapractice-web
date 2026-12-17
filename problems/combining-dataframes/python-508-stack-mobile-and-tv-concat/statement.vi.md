# Gộp báo cáo mobile và TV (concat)

> Chủ đề: **Kết hợp bảng: merge, join & concat** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **CineVerse**, một dịch vụ xem phim trực tuyến (hư cấu) ở Đông Nam Á. `users` là thuê bao, `titles` là danh mục nội dung, `watch_sessions` có mỗi phiên xem một dòng và `ratings` chứa đánh giá sao. Hai nhóm làm hai bảng riêng: một cho phiên xem trên Mobile, một cho TV. Hãy tạo một bảng gộp.

Bài này chỉ dùng bảng `watch_sessions`.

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

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(watch_sessions):
    ...
```

## Yêu cầu

- `mobile` = phiên có `device == 'Mobile'`, thêm cột `source = 'mobile_team'`; `tv` = phiên có `device == 'TV'`, `source = 'tv_team'`.
- Xếp `mobile` lên trên `tv` bằng `pd.concat`, dùng index mới 0..n-1 (`ignore_index=True`).
- Trả về `session_id`, `device`, `minutes_watched`, `source`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `session_id` | Phiên |
| 2 | `device` | Thiết bị |
| 3 | `minutes_watched` | Số phút |
| 4 | `source` | Bảng của nhóm nào |

**Sắp xếp:** Các dòng Mobile trước, rồi các dòng TV, mỗi nhóm giữ thứ tự gốc. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (13/13 dòng)

| session_id | device | minutes_watched | source |
|---|---|---|---|
| 7 | Mobile | 70 | mobile_team |
| 8 | Mobile | 40 | mobile_team |
| 12 | Mobile | 130 | mobile_team |
| 19 | Mobile | 12 | mobile_team |
| 25 | Mobile | 95 | mobile_team |
| 26 | Mobile | 110 | mobile_team |
| 3 | TV | 12 | tv_team |
| 10 | TV | 12 | tv_team |
| 14 | TV | 5 | tv_team |
| 18 | TV | 12 | tv_team |
| 20 | TV | 12 | tv_team |
| 22 | TV | 25 | tv_team |
| 24 | TV | 12 | tv_team |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
