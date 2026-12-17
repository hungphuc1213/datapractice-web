# Tuần tốt nhất của mỗi lớp (unstack / stack)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Với mỗi lớp, tìm tuần có nhiều lượt tập nhất trên mọi chi nhánh.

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

- Cộng lượt theo `class_type` và `week_start` (một Series có index 2 cấp), rồi `unstack('week_start')` với 0 cho tuần thiếu.
- `best_week` = tuần (cột) có tổng cao nhất ở mỗi dòng (`idxmax(axis=1)`, bằng nhau lấy tuần đầu) dạng văn bản `'YYYY-MM-DD'`; `best_visits` = tổng đó.
- `weeks_active` = số tuần có lượt > 0 (đếm sau khi `stack()` bảng rộng, lọc > 0).
- Trả về `class_type`, `best_week`, `best_visits`, `weeks_active`, sắp theo `class_type`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `class_type` | Lớp |
| 2 | `best_week` | Tuần nhiều lượt nhất |
| 3 | `best_visits` | Lượt trong tuần đó |
| 4 | `weeks_active` | Số tuần có lượt tập |

**Sắp xếp:** `class_type` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| class_type | best_week | best_visits | weeks_active |
|---|---|---|---|
| HIIT | 2026-06-15 | 6 | 3 |
| Pilates | 2026-06-08 | 10 | 3 |
| Spin | 2026-06-08 | 10 | 2 |
| Yoga | 2026-06-01 | 10 | 2 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
