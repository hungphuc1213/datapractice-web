# Chuyển khảo sát từ dạng wide sang long (melt)

> Chủ đề: **Pivot table & đổi cấu trúc bảng** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FitTrack**, một chuỗi phòng tập (hư cấu) ở TP.HCM. `class_attendance` ở dạng **dài** (mỗi hội viên, chi nhánh, lớp và tuần một dòng) còn `member_survey` ở dạng **rộng** (mỗi câu hỏi khảo sát một cột). Công cụ BI cần mỗi hội viên và câu hỏi một dòng thay vì mỗi câu hỏi một cột.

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

- Melt bốn cột `score_*`: `id_vars=['member_id', 'gym']`, cột mới `aspect` và `score`.
- `aspect` bỏ tiền tố `score_` (ví dụ `'trainers'`). Bỏ các dòng có `score` bị thiếu.
- Trả về `member_id`, `gym`, `aspect`, `score`, sắp theo `member_id`, rồi `aspect`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `member_id` | Hội viên |
| 2 | `gym` | Chi nhánh |
| 3 | `aspect` | 'trainers' / 'equipment' / 'cleanliness' / 'value' |
| 4 | `score` | Điểm |

**Sắp xếp:** `member_id`, rồi `aspect`, đều tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (31/31 dòng)

| member_id | gym | aspect | score |
|---|---|---|---|
| 2001 | Phu My Hung | equipment | 5 |
| 2001 | Phu My Hung | trainers | 7 |
| 2001 | Phu My Hung | value | 5 |
| 2002 | Thao Dien | cleanliness | 8 |
| 2002 | Thao Dien | equipment | 4 |
| 2002 | Thao Dien | trainers | 9 |
| 2002 | Thao Dien | value | 9 |
| 2003 | Thao Dien | cleanliness | 5 |
| 2003 | Thao Dien | equipment | 4 |
| 2003 | Thao Dien | trainers | 8 |
| 2003 | Thao Dien | value | 9 |
| 2004 | Phu My Hung | cleanliness | 6 |
| 2004 | Phu My Hung | equipment | 10 |
| 2004 | Phu My Hung | trainers | 7 |
| 2004 | Phu My Hung | value | 8 |
| 2005 | Thao Dien | cleanliness | 5 |
| 2005 | Thao Dien | equipment | 6 |
| 2005 | Thao Dien | trainers | 5 |
| 2005 | Thao Dien | value | 9 |
| 2006 | Phu My Hung | cleanliness | 7 |
| 2006 | Phu My Hung | equipment | 8 |
| 2006 | Phu My Hung | trainers | 10 |
| 2006 | Phu My Hung | value | 8 |
| 2007 | Thao Dien | cleanliness | 9 |
| 2007 | Thao Dien | equipment | 6 |
| 2007 | Thao Dien | trainers | 9 |
| 2007 | Thao Dien | value | 3 |
| 2008 | District 1 | cleanliness | 8 |
| 2008 | District 1 | equipment | 9 |
| 2008 | District 1 | trainers | 9 |
| 2008 | District 1 | value | 6 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
