# Nhân viên xin nghỉ vào lúc nào?

> Chủ đề: **Nhân sự và tỷ lệ nghỉ việc** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Nghỉ trong những tháng đầu là dấu hiệu của tuyển dụng và hội nhập, nghỉ muộn là dấu hiệu thiếu lộ trình thăng tiến. Hãy phân loại đơn xin nghỉ theo thâm niên.

## Dữ liệu

**`leavers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Nhân viên |
| `hire_date` | datetime64 | Ngày làm việc đầu tiên |
| `leave_date` | datetime64 | Ngày đầu tiên không còn làm |
| `reason` | str | `resigned` hoặc `dismissed` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(leavers):
    ...
```

## Yêu cầu

- Chỉ dùng `resigned`.
- Chia nhóm theo thời gian **lịch**: nghỉ trước khi đủ 6 tháng, trước 1 năm, trước 3 năm, muộn hơn. Đúng 6 tháng đã thuộc nhóm thứ hai.
- Luôn trả về bốn dòng `1. under 6 months`, `2. 6 to 12 months`, `3. 1 to 3 years`, `4. 3 years and more`, ghi 0 nếu không có ai.
- `share_pct` = tỷ trọng trong tổng số đơn xin nghỉ, 1 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `tenure` | Nhóm thâm niên |
| 2 | `leavers` | Số người xin nghỉ |
| 3 | `share_pct` | Tỷ trọng |

**Sắp xếp:** `tenure`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| tenure | leavers | share_pct |
|---|---|---|
| 1. under 6 months | 11 | 33.3 |
| 2. 6 to 12 months | 9 | 27.3 |
| 3. 1 to 3 years | 9 | 27.3 |
| 4. 3 years and more | 4 | 12.1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
