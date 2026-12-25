# Headcount bridge theo từng tháng

> Chủ đề: **Nhân sự và tỷ lệ nghỉ việc** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Phòng tài chính hỏi vì sao headcount thay đổi. Hãy lập bảng tháng 1 đến tháng 6/2026, trong đó số cuối tháng này bằng đúng số đầu tháng sau.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Nhân viên |
| `hire_date` | datetime64 | Ngày làm việc đầu tiên |
| `leave_date` | datetime64 | Ngày đầu tiên không còn làm, trống = còn làm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(employees):
    ...
```

## Yêu cầu

- Có mặt tại một ngày = vào làm từ ngày đó trở về trước, và `leave_date` trống hoặc **sau** ngày đó.
- `opening` = có mặt ngày cuối tháng trước, `closing` = có mặt ngày cuối tháng này.
- `joined` = vào làm trong tháng.
- `left` = opening + joined − closing.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | `YYYY-MM` |
| 2 | `opening` | Headcount đầu tháng |
| 3 | `joined` | Vào làm |
| 4 | `left` | Nghỉ việc |
| 5 | `closing` | Headcount cuối tháng |

**Sắp xếp:** `month` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| month | opening | joined | left | closing |
|---|---|---|---|---|
| 2026-01 | 17 | 3 | 1 | 19 |
| 2026-02 | 19 | 4 | 0 | 23 |
| 2026-03 | 23 | 1 | 1 | 23 |
| 2026-04 | 23 | 2 | 1 | 24 |
| 2026-05 | 24 | 3 | 2 | 25 |
| 2026-06 | 25 | 4 | 2 | 27 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
