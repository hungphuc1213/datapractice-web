# Nhóm nào nghỉ việc nhiều hơn?

> Chủ đề: **Gắn kết và nghỉ việc** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). HR muốn biết nên hành động ở đâu trước. Hãy so các nhóm, đừng xét từng cá nhân: người có yếu tố đó nghỉ bao nhiêu, và người không có thì sao?

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Mã nhân viên |
| `compa_ratio` | float | Lương / midpoint |
| `years_since_promotion` | int | Số năm tròn từ lần thăng cấp cuối |
| `manager_changes` | int | Số lần đổi quản lý trong năm |
| `left_within_12m` | int | 1 = nghỉ trong 12 tháng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(employees):
    ...
```

## Yêu cầu

- Ba yếu tố: `Compa-ratio below 0.85`, `No promotion for 3 years` (từ 3 năm), `Manager changed twice or more`.
- `employees` = số người **có** yếu tố đó.
- `rate_with_pct` và `rate_without_pct` = tỷ lệ nghỉ ở mỗi nhóm, 1 chữ số.
- `times_higher` = tỷ lệ có / tỷ lệ không có, từ tỷ lệ chưa làm tròn, 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `factor` | Yếu tố |
| 2 | `employees` | Số người có yếu tố |
| 3 | `rate_with_pct` | Tỷ lệ khi có |
| 4 | `rate_without_pct` | Tỷ lệ khi không có |
| 5 | `times_higher` | Cao gấp mấy lần |

**Sắp xếp:** `times_higher` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| factor | employees | rate_with_pct | rate_without_pct | times_higher |
|---|---|---|---|---|
| Compa-ratio below 0.85 | 50 | 44 | 14.5 | 3.03 |
| No promotion for 3 years | 95 | 25.3 | 19.8 | 1.28 |
| Manager changed twice or more | 39 | 20.5 | 23.2 | 0.88 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
