# Pivot lượt tập kèm dòng/cột tổng (margins)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Báo cáo tháng cần ma trận chi nhánh × lớp có thêm dòng **Total** và cột **Total**.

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

- `pivot_table(index='gym', columns='class_type', values='visits', aggfunc='sum', fill_value=0, margins=True, margins_name='Total')`.
- Trả về với `gym` là một cột (dòng cuối có `gym == 'Total'`). Giá trị là số nguyên.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `gym` | Chi nhánh hoặc 'Total' |
| 2 | `<class_type> …` | Lượt theo lớp |
| 3 | `Total` | Tổng dòng |

**Sắp xếp:** Các chi nhánh theo bảng chữ cái, dòng `Total` ở cuối. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| gym | HIIT | Pilates | Spin | Yoga | Total |
|---|---|---|---|---|---|
| District 1 | 10 | 0 | 0 | 2 | 12 |
| Phu My Hung | 0 | 5 | 5 | 0 | 10 |
| Thao Dien | 4 | 13 | 10 | 9 | 36 |
| Total | 14 | 18 | 15 | 11 | 58 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
