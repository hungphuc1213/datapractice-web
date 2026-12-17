# Ma trận hội viên × lớp kèm lớp yêu thích nhất

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Huấn luyện viên muốn mỗi hội viên một dòng: lượt tập theo lớp, tổng, lớp yêu thích và điểm khảo sát trung bình của hội viên.

## Dữ liệu

**`class_attendance`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `member_id` | int | Hội viên |
| `gym` | str | Chi nhánh: `'District 1'`, `'Thao Dien'` hoặc `'Phu My Hung'` |
| `class_type` | str | `'Yoga'`, `'HIIT'`, `'Spin'`, `'Pilates'` hoặc `'Boxing'` |
| `week_start` | datetime64 | Thứ Hai của tuần |
| `visits` | int | Số lượt trong tuần (mỗi hội viên, chi nhánh, lớp và tuần một dòng) |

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
def solve(class_attendance, member_survey):
    ...
```

## Yêu cầu

- Lượt theo hội viên và lớp (`pivot_table`, sum, 0 khi không có), chỉ những hội viên có trong `class_attendance`.
- `total` = tổng trên các lớp; `favourite` = lớp có nhiều lượt nhất (bằng nhau chọn lớp đứng trước theo bảng chữ cái).
- `avg_score` = trung bình các câu trả lời `score_*` không thiếu của hội viên (qua `melt`), làm tròn **2 chữ số thập phân**; thiếu khi hội viên không có trong khảo sát.
- Trả về `member_id`, các cột lớp (theo bảng chữ cái), `total`, `favourite`, `avg_score`, sắp theo `member_id`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `member_id` | Hội viên |
| 2 | `<class_type> …` | Lượt theo lớp |
| 3 | `total` | Tổng lượt |
| 4 | `favourite` | Lớp tập nhiều nhất |
| 5 | `avg_score` | Điểm khảo sát trung bình |

**Sắp xếp:** `member_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| member_id | HIIT | Pilates | Spin | Yoga | total | favourite | avg_score |
|---|---|---|---|---|---|---|---|
| 2001 | 0 | 5 | 1 | 0 | 6 | Pilates | 5.67 |
| 2002 | 6 | 0 | 0 | 2 | 8 | HIIT | 7.5 |
| 2003 | 0 | 5 | 5 | 2 | 12 | Pilates | 6.5 |
| 2004 | 4 | 0 | 0 | 0 | 4 | HIIT | 7.75 |
| 2005 | 0 | 0 | 2 | 5 | 7 | Yoga | 6.25 |
| 2006 | 0 | 8 | 3 | 2 | 13 | Pilates | 8.25 |
| 2007 | 4 | 0 | 0 | 0 | 4 | HIIT | 6.75 |
| 2008 | 0 | 0 | 4 | 0 | 4 | Spin | 8 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
