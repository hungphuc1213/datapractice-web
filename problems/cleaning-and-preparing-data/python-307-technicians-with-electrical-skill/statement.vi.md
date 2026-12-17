# Tìm thợ có kỹ năng điện

> Chủ đề: **Làm sạch dữ liệu với pandas** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **QuickFix**, một dịch vụ sửa chữa tại nhà (hư cấu) ở Việt Nam. Lượt đặt đến từ app, tổng đài và cửa hàng đối tác, và không ai kiểm tra dữ liệu đầu vào. `bookings` có mỗi lượt đặt một dòng và `technicians` liệt kê đội thợ. Một việc điện khẩn cấp cần danh sách thợ có kỹ năng **electrical**, kèm số kỹ năng mỗi người có.

Bài này chỉ dùng bảng `technicians`.

## Dữ liệu

**`technicians`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `technician_id` | int | Mã thợ (duy nhất) |
| `full_name` | str | Họ tên |
| `skills` | str | Các kỹ năng ngăn cách bằng `;` hoặc `,` với khoảng trắng tùy ý, ví dụ `'plumbing; Electrical ,ac'`; có thể thiếu |
| `hired_on` | datetime64 | Ngày tuyển dụng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(technicians):
    ...
```

## Yêu cầu

- Tách `skills` theo `;` hoặc `,`, bỏ khoảng trắng và viết thường từng kỹ năng; bỏ qua các mảnh rỗng.
- Giữ các thợ có danh sách kỹ năng chứa đúng `'electrical'` (`'electrician-helper'` **không** tính).
- `skill_count` = số kỹ năng không rỗng.
- Trả về `technician_id`, `full_name`, `skill_count`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `technician_id` | Mã thợ |
| 2 | `full_name` | Họ tên |
| 3 | `skill_count` | Số kỹ năng |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| technician_id | full_name | skill_count |
|---|---|---|
| 1 | Dang Quoc Huy | 3 |
| 3 | Bui Lan Anh | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
