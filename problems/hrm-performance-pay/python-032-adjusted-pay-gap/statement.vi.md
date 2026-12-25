# Từ chênh lệch lương thô đến chênh lệch điều chỉnh

> Chủ đề: **Hiệu suất và lương thưởng** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Chênh lệch lương thô trộn hai câu hỏi: việc như nhau có trả như nhau không, và ai được giữ vị trí senior? Hãy tách chúng ra.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Mã nhân viên |
| `level` | str | Cấp bậc |
| `gender` | str | `F` hoặc `M` |
| `salary` | int | Lương tháng (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(employees):
    ...
```

## Yêu cầu

- `Unadjusted gap` = (trung bình của mọi nam − trung bình của mọi nữ) / trung bình của mọi nam × 100.
- Chênh lệch của một cấp = cùng công thức trong cấp đó. Bỏ cấp không có nữ hoặc không có nam.
- `Adjusted gap` = trung bình các chênh lệch theo cấp, **trọng số là số nữ** của cấp.
- `Explained by level` = chưa điều chỉnh − đã điều chỉnh. Chỉ làm tròn ở bước cuối, 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `metric` | Tên chỉ số |
| 2 | `value_pct` | Giá trị theo % |

**Sắp xếp:** thứ tự nêu ở trên. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| metric | value_pct |
|---|---|
| Unadjusted gap | 26.67 |
| Adjusted gap | 3.32 |
| Explained by level | 23.35 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
