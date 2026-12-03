# Thực tế so với target và tháng trước

> Khóa: **KPI Metrics** · Chủ đề: **Phân tích biến động KPI** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bếp Nhà, một chuỗi siêu thị thực phẩm giả lập có cửa hàng ở nhiều vùng. Ban giám đốc muốn hiểu vì sao số liệu tháng này biến động.

## Dữ liệu

**`monthly_revenue`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | ngày đầu tháng |
| `region` | TEXT | vùng |
| `revenue` | BIGINT | doanh thu (VND) |

**`targets`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | ngày đầu tháng |
| `region` | TEXT | vùng |
| `target` | BIGINT | target doanh thu (VND) |

## Yêu cầu

- Chỉ báo cáo **tháng gần nhất** trong `monthly_revenue`, mỗi vùng một dòng.
- `vs_target_pct` = (revenue - target) / target × 100; `vs_last_month_pct` = (revenue - doanh thu tháng trước của cùng vùng) / doanh thu đó × 100.
- Cả hai làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | vùng |
| 2 | `revenue` | doanh thu tháng gần nhất |
| 3 | `target` | target |
| 4 | `vs_target_pct` | % vượt (+) hoặc hụt (-) target |
| 5 | `vs_last_month_pct` | % thay đổi so với tháng trước |

**Sắp xếp:** Theo `vs_target_pct` giảm dần, rồi `region` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| region | revenue | target | vs_target_pct | vs_last_month_pct |
|---|---|---|---|---|
| South | 8202539566 | 8473000000 | -3.19 | 22.64 |
| North | 5404394588 | 6138000000 | -11.95 | -0.62 |
| Central | 3984461259 | 5160000000 | -22.78 | -23.83 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
