# Ai được trả thấp so với vị trí?

> Khóa: **HR & People Analytics** · Chủ đề: **Hiệu suất và lương thưởng** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Trước đợt điều chỉnh lương, HR cần danh sách nhân viên đang ở vùng thấp trong khung lương của cấp bậc mình.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | INTEGER | mã nhân viên |
| `department` | TEXT | phòng ban |
| `level` | TEXT | cấp bậc |
| `salary` | INTEGER | lương tháng (VND) |

**`salary_ranges`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `level` | TEXT | cấp bậc |
| `min_salary` | INTEGER | tối thiểu |
| `midpoint` | INTEGER | điểm giữa |
| `max_salary` | INTEGER | tối đa |

## Yêu cầu

- Giữ nhân viên có compa-ratio (lương / midpoint, chưa làm tròn) **dưới 0,9**, hoặc lương thấp hơn mức tối thiểu của khung.
- `compa_ratio` 2 chữ số. `range_position_pct` = (lương − tối thiểu) / (tối đa − tối thiểu) × 100, 1 chữ số. Giá trị âm khi dưới mức tối thiểu.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `employee_id` | mã nhân viên |
| 2 | `level` | cấp bậc |
| 3 | `salary` | lương |
| 4 | `compa_ratio` | lương / midpoint |
| 5 | `range_position_pct` | vị trí trong khung |

**Sắp xếp:** Theo `compa_ratio`, rồi `employee_id`.

## Kết quả mẫu trên dữ liệu ví dụ (11/11 dòng)

| employee_id | level | salary | compa_ratio | range_position_pct |
|---|---|---|---|---|
| 16 | Junior | 12700000 | 0.67 | -13 |
| 20 | Junior | 14200000 | 0.75 | 2 |
| 23 | Lead | 38500000 | 0.77 | -7.5 |
| 8 | Junior | 14900000 | 0.78 | 9 |
| 22 | Senior | 28500000 | 0.81 | 3.6 |
| 14 | Senior | 28600000 | 0.82 | 4.3 |
| 2 | Senior | 29500000 | 0.84 | 10.7 |
| 4 | Junior | 16000000 | 0.84 | 20 |
| 11 | Lead | 42100000 | 0.84 | 10.5 |
| 10 | Senior | 30800000 | 0.88 | 20 |
| 17 | Analyst | 22100000 | 0.88 | 21 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
