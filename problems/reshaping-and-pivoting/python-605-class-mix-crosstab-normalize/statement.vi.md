# Cơ cấu lớp theo chi nhánh (crosstab)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Marketing so sánh cơ cấu lớp của từng chi nhánh: bao nhiêu phần trăm lượt tập của chi nhánh dành cho mỗi lớp?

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

- `pd.crosstab(gym, class_type, values=visits, aggfunc='sum', normalize='index')` × 100, làm tròn **1 chữ số thập phân**; ô trống **0**.
- Mỗi dòng cộng lại khoảng 100. Trả về `gym` cùng mỗi lớp có trong dữ liệu một cột, sắp theo `gym`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `gym` | Chi nhánh |
| 2 | `<class_type>` | % lượt tập của chi nhánh |

**Sắp xếp:** `gym` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| gym | HIIT | Pilates | Spin | Yoga |
|---|---|---|---|---|
| District 1 | 83.3 | 0 | 0 | 16.7 |
| Phu My Hung | 0 | 50 | 50 | 0 |
| Thao Dien | 11.1 | 36.1 | 27.8 | 25 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
