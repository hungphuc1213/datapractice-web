# Turnover theo phòng ban

> Khóa: **HR & People Analytics** · Chủ đề: **Nhân sự và tỷ lệ nghỉ việc** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Ban lãnh đạo muốn biết turnover năm 2025 của từng phòng ban, và bao nhiêu trong đó do nhân viên tự quyết định.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | INTEGER | nhân viên |
| `department` | TEXT | phòng ban |
| `hire_date` | DATE | ngày làm việc đầu tiên |
| `leave_date` | DATE | ngày đầu tiên không còn làm việc, NULL = còn làm |
| `reason` | TEXT | 'resigned', 'dismissed' hoặc 'contract ended'; NULL = còn làm |

## Yêu cầu

- `hc_start` = có mặt ngày 2025-01-01, `hc_end` = có mặt ngày 2025-12-31 (`leave_date` là ngày đầu tiên không còn làm).
- `leavers` = `leave_date` từ 2025-01-02 đến 2025-12-31. (Người có `leave_date` ngày 1/1 không thuộc `hc_start`.)
- `turnover_pct` = leavers / trung bình của `hc_start` và `hc_end` × 100, 1 chữ số. `voluntary_pct` = tương tự nhưng chỉ tính `resigned`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | phòng ban |
| 2 | `hc_start` | headcount ngày 1/1 |
| 3 | `hc_end` | headcount ngày 31/12 |
| 4 | `leavers` | số người nghỉ |
| 5 | `turnover_pct` | turnover |
| 6 | `voluntary_pct` | turnover tự nguyện |

**Sắp xếp:** Theo `department` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| department | hc_start | hc_end | leavers | turnover_pct | voluntary_pct |
|---|---|---|---|---|---|
| Engineering | 9 | 8 | 2 | 23.5 | 11.8 |
| Finance | 8 | 11 | 2 | 21.1 | 0 |
| Sales | 10 | 11 | 3 | 28.6 | 9.5 |
| Support | 7 | 9 | 2 | 25 | 12.5 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
