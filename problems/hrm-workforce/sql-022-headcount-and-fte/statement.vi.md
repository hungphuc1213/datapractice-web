# Headcount và FTE ngày 31/12

> Khóa: **HR & People Analytics** · Chủ đề: **Nhân sự và tỷ lệ nghỉ việc** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Báo cáo thường niên cần số nhân sự đúng tại ngày 31/12/2025, không phải hôm nay.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | INTEGER | nhân viên |
| `department` | TEXT | phòng ban |
| `hire_date` | DATE | ngày làm việc đầu tiên |
| `leave_date` | DATE | ngày đầu tiên không còn làm việc, NULL = còn làm |
| `workload_pct` | INTEGER | hợp đồng, 100 = toàn thời gian |

## Yêu cầu

- Đếm nhân viên có mặt ngày 2025-12-31: vào làm từ ngày đó trở về trước và chưa nghỉ. `leave_date` là **ngày đầu tiên không còn làm việc**.
- `fte` = tổng `workload_pct` / 100, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | phòng ban |
| 2 | `headcount` | số người |
| 3 | `fte` | FTE |

**Sắp xếp:** Theo `department` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| department | headcount | fte |
|---|---|---|
| Engineering | 5 | 3 |
| Finance | 6 | 5.5 |
| Sales | 6 | 4.8 |
| Support | 6 | 6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
