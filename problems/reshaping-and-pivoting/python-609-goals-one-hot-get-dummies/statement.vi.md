# Mã hóa one-hot mục tiêu hội viên (get_dummies)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Nhóm data science muốn mục tiêu ở dạng cột 0/1, mỗi mục tiêu một cột, để đưa vào mô hình.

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

- `member_survey['goals'].str.get_dummies(sep='|')` cho mỗi mục tiêu có trong dữ liệu một cột 0/1 (theo bảng chữ cái); hội viên không có mục tiêu nhận toàn 0.
- Thêm tiền tố `goal_` và thay khoảng trắng bằng `_` (ví dụ `goal_weight_loss`).
- Trả về `member_id` rồi đến các cột mục tiêu.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `member_id` | Hội viên |
| 2 | `goal_<name>` | 1 khi hội viên chọn mục tiêu đó, ngược lại 0 |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| member_id | goal_endurance | goal_flexibility | goal_strength | goal_weight_loss |
|---|---|---|---|---|
| 2001 | 1 | 0 | 0 | 0 |
| 2002 | 0 | 0 | 0 | 0 |
| 2003 | 0 | 0 | 1 | 1 |
| 2004 | 0 | 1 | 0 | 1 |
| 2005 | 0 | 0 | 0 | 0 |
| 2006 | 0 | 0 | 0 | 1 |
| 2007 | 0 | 1 | 0 | 0 |
| 2008 | 0 | 0 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
