# Đếm mục tiêu của hội viên (explode)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Khảo sát lưu nhiều mục tiêu trong một ô văn bản. Đếm số hội viên chọn mỗi mục tiêu.

Bài này chỉ dùng bảng `member_survey`.

## Dữ liệu

**`member_survey`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `member_id` | int | Hội viên (duy nhất trong bảng) |
| `gym` | str | Chi nhánh chính |
| `score_trainers` | int | Điểm 1-10 cho huấn luyện viên |
| `score_equipment` | int | Điểm 1-10 cho thiết bị |
| `score_cleanliness` | int | Điểm 1-10 cho vệ sinh; **thiếu** khi câu hỏi bị bỏ qua |
| `score_value` | int | Điểm 1-10 cho giá trị so với chi phí |
| `goals` | str | Các mục tiêu được chọn, ngăn cách bằng `|`, ví dụ `'weight loss|strength'`; có thể thiếu |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(member_survey):
    ...
```

## Yêu cầu

- Tách `goals` theo `|`, mỗi mục tiêu một dòng bằng `explode`; bỏ qua hội viên không có mục tiêu.
- Hội viên chọn cùng một mục tiêu hai lần chỉ được tính **một lần** cho mục tiêu đó.
- Trả về `goal`, `members`, sắp theo `members` từ cao xuống thấp, rồi `goal`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `goal` | Mục tiêu |
| 2 | `members` | Số hội viên chọn |

**Sắp xếp:** `members` giảm dần, rồi `goal` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| goal | members |
|---|---|
| weight loss | 3 |
| flexibility | 2 |
| endurance | 1 |
| strength | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
