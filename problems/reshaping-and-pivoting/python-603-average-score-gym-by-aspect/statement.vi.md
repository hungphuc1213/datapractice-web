# Điểm trung bình theo chi nhánh và khía cạnh

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Ban lãnh đạo muốn một bảng gọn: mỗi chi nhánh một dòng, mỗi khía cạnh một cột, điểm trung bình.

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

- Trung bình mỗi cột `score_*` theo `gym`, bỏ qua câu trả lời bị thiếu, làm tròn **2 chữ số thập phân**.
- Các cột: `gym`, `cleanliness`, `equipment`, `trainers`, `value` (tên khía cạnh bỏ tiền tố, theo bảng chữ cái).
- Sắp theo `gym`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `gym` | Chi nhánh |
| 2 | `cleanliness … value` | Điểm trung bình của mỗi khía cạnh |

**Sắp xếp:** `gym` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| gym | cleanliness | equipment | trainers | value |
|---|---|---|---|---|
| District 1 | 8 | 9 | 9 | 6 |
| Phu My Hung | 6.5 | 7.67 | 8 | 7 |
| Thao Dien | 6.75 | 5 | 7.75 | 7.5 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
