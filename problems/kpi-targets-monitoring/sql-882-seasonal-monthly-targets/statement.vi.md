# Target tháng theo mùa vụ năm trước

> Khóa: **KPI Metrics** · Chủ đề: **Đặt target & theo dõi KPI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bếp Nhà, một chuỗi siêu thị thực phẩm giả lập có cửa hàng ở nhiều vùng. Ban giám đốc muốn hiểu vì sao số liệu tháng này biến động.

## Dữ liệu

**`sales_2025`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | ngày đầu tháng năm 2025 |
| `revenue` | BIGINT | doanh thu (VND) |

**`annual_target`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `year` | INTEGER | 2026 |
| `target` | BIGINT | target doanh thu cả năm (VND) |

## Yêu cầu

- Chia target năm 2026 cho 12 tháng theo tỷ trọng doanh thu của từng tháng trong năm 2025.
- `share_pct` = doanh thu tháng / tổng năm 2025 × 100 (2 chữ số); `target` = target năm × tỷ trọng (0 chữ số, từ tỷ trọng chưa làm tròn).
- `month_2026` = cùng tháng đó của năm 2026.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_2026` | ngày đầu tháng năm 2026 |
| 2 | `share_pct` | tỷ trọng trong năm (%) |
| 3 | `target` | target tháng (VND) |

**Sắp xếp:** Theo `month_2026` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (12/12 dòng)

| month_2026 | share_pct | target |
|---|---|---|
| 2026-01-01 | 9.7 | 1590762125 |
| 2026-02-01 | 8.78 | 1439260970 |
| 2026-03-01 | 12.78 | 2095765974 |
| 2026-04-01 | 8.7 | 1426635874 |
| 2026-05-01 | 7.62 | 1249884527 |
| 2026-06-01 | 6.77 | 1111008468 |
| 2026-07-01 | 6.77 | 1111008468 |
| 2026-08-01 | 7.7 | 1262509623 |
| 2026-09-01 | 7.78 | 1275134719 |
| 2026-10-01 | 7.08 | 1161508853 |
| 2026-11-01 | 6.7 | 1098383372 |
| 2026-12-01 | 9.62 | 1578137028 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
