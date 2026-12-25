# Tỷ lệ vắng mặt theo ngày làm việc

> Khóa: **HR & People Analytics** · Chủ đề: **Gắn kết và nghỉ việc** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Các đợt vắng được lưu theo khoảng thời gian. Có đợt bắt đầu từ tháng 5, có đợt kéo sang tháng 7, nhiều đợt đi qua cuối tuần. Hãy tính tỷ lệ nghỉ ốm của tháng 6/2026.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | INTEGER | mã nhân viên |
| `department` | TEXT | phòng ban |

**`absences`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `absence_id` | INTEGER | đợt vắng |
| `employee_id` | INTEGER | nhân viên |
| `start_date` | DATE | ngày đầu |
| `end_date` | DATE | ngày cuối (tính cả ngày này) |
| `kind` | TEXT | 'sick' hoặc 'holiday' |

## Yêu cầu

- Chỉ tính ngày `sick` từ thứ Hai đến thứ Sáu trong khoảng 2026-06-01 đến 2026-06-30 (22 ngày làm việc, không có ngày lễ).
- Nếu hai đợt của một người chồng nhau, mỗi ngày chỉ tính **một lần**.
- `absence_rate_pct` = số ngày vắng / (số nhân viên × 22) × 100, 2 chữ số. Tính mọi nhân viên, kể cả người không vắng ngày nào.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | phòng ban |
| 2 | `employees` | số nhân viên |
| 3 | `persons_absent` | số người có ngày ốm trong tháng 6 |
| 4 | `absent_days` | số ngày làm việc bị ốm |
| 5 | `absence_rate_pct` | tỷ lệ vắng mặt |

**Sắp xếp:** Theo `department` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| department | employees | persons_absent | absent_days | absence_rate_pct |
|---|---|---|---|---|
| Engineering | 7 | 4 | 31 | 20.13 |
| Sales | 6 | 1 | 10 | 7.58 |
| Support | 3 | 0 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
