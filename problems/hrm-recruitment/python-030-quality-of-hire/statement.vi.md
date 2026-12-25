# Chất lượng tuyển dụng, đánh giá công bằng

> Chủ đề: **Phân tích tuyển dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Nguồn nào mang về người gắn bó? Người mới vào năm tuần thì chưa đạt cũng chưa trượt bài kiểm tra sáu tháng. Ngày báo cáo là 30/6/2026.

## Dữ liệu

**`hires`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Nhân viên |
| `source` | str | Nguồn |
| `start_date` | datetime64 | Ngày làm việc đầu tiên |
| `leave_date` | datetime64 | Ngày đầu tiên không còn làm, trống = còn làm |

**`source_cost`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `source` | str | Nguồn |
| `cost` | int | Tổng chi phí (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(hires, source_cost):
    ...
```

## Yêu cầu

- `judged` = người vào làm ít nhất 6 tháng lịch trước 2026-06-30, kể cả người đã nghỉ.
- `stayed` = người trong nhóm judged vẫn còn làm sau 6 tháng kể từ ngày bắt đầu.
- `stay_rate_pct` = stayed / judged × 100, 1 chữ số; `NaN` khi chưa đánh giá được ai.
- `cost_per_hire` = chi phí / **tất cả** người tuyển được, 0 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `source` | Nguồn |
| 2 | `hires` | Số người tuyển được |
| 3 | `judged` | Đã đủ thời gian đánh giá |
| 4 | `stayed` | Ở lại đủ 6 tháng |
| 5 | `stay_rate_pct` | Tỷ lệ ở lại |
| 6 | `cost_per_hire` | Chi phí mỗi người |

**Sắp xếp:** `source` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| source | hires | judged | stayed | stay_rate_pct | cost_per_hire |
|---|---|---|---|---|---|
| Agency | 6 | 5 | 5 | 100 | 33333333 |
| Job site | 18 | 13 | 8 | 61.5 | 6055556 |
| Referral | 10 | 6 | 6 | 100 | 3000000 |
| University | 4 | 0 | 0 |  | 5000000 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
