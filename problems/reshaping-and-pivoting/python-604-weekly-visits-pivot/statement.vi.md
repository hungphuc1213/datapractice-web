# Lượt tập hằng tuần theo lớp (pivot)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Bảng xu hướng hằng tuần: mỗi tuần một dòng, mỗi lớp một cột, tổng lượt tập.

Bài này chỉ dùng bảng `class_attendance`.

## Dữ liệu

**`class_attendance`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `member_id` | int | Hội viên |
| `gym` | str | Chi nhánh: `'District 1'`, `'Thao Dien'` hoặc `'Phu My Hung'` |
| `class_type` | str | `'Yoga'`, `'HIIT'`, `'Spin'`, `'Pilates'` hoặc `'Boxing'` |
| `week_start` | datetime64 | Thứ Hai của tuần |
| `visits` | int | Số lượt trong tuần (mỗi hội viên, chi nhánh, lớp và tuần một dòng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(class_attendance):
    ...
```

## Yêu cầu

- Cộng `visits` theo `week_start` và `class_type` trước, rồi `pivot` (không phải pivot_table) với `index='week_start'`, `columns='class_type'`.
- Tổ hợp thiếu → **0**, giá trị là số nguyên.
- `week` = `week_start` dạng văn bản `'YYYY-MM-DD'` làm cột đầu; sắp theo `week`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | Thứ Hai dạng 'YYYY-MM-DD' |
| 2 | `<class_type>` | Tổng lượt tập |

**Sắp xếp:** `week` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| week | HIIT | Pilates | Spin | Yoga |
|---|---|---|---|---|
| 2026-06-01 | 3 | 3 | 0 | 10 |
| 2026-06-08 | 5 | 10 | 10 | 0 |
| 2026-06-15 | 6 | 5 | 5 | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
