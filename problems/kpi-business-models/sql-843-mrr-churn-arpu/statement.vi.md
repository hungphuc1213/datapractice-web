# MRR, churn rate và ARPU

> Khóa: **KPI Metrics** · Chủ đề: **KPI theo mô hình kinh doanh** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FitBee, một app thể dục giả lập bán theo gói thuê bao tháng. Phòng tài chính theo dõi doanh thu định kỳ và churn mỗi tháng.

## Dữ liệu

**`subscriptions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sub_id` | INTEGER | mã thuê bao |
| `user_id` | TEXT | người thuê bao |
| `monthly_price` | INTEGER | giá mỗi tháng (VND) |
| `start_date` | DATE | ngày đầu tiên còn hiệu lực |
| `end_date` | DATE | ngày hủy: ngày đầu tiên không còn hiệu lực; NULL = vẫn đang dùng |

**`months`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month_start` | DATE | ngày đầu của tháng báo cáo |

## Yêu cầu

- Một thuê bao **còn hiệu lực vào ngày x** khi `start_date <= x` và (`end_date` là NULL hoặc `end_date > x`).
- Với mỗi tháng trong `months`: `active_subs` = số thuê bao còn hiệu lực vào `month_start`; `mrr` = tổng `monthly_price` của chúng.
- `churned` = số thuê bao còn hiệu lực vào `month_start` có `end_date` nằm trong tháng đó (trước ngày đầu tháng sau).
- `churn_rate` = churned / active_subs × 100 (2 chữ số); `arpu` = mrr / active_subs (0 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | tháng |
| 2 | `active_subs` | thuê bao còn hiệu lực đầu tháng |
| 3 | `mrr` | doanh thu định kỳ tháng |
| 4 | `churned` | thuê bao hủy trong tháng |
| 5 | `churn_rate` | % thuê bao đầu tháng bị hủy |
| 6 | `arpu` | doanh thu trung bình mỗi thuê bao |

**Sắp xếp:** Theo `month_start` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| month_start | active_subs | mrr | churned | churn_rate | arpu |
|---|---|---|---|---|---|
| 2026-01-01 | 4 | 696000 | 1 | 25 | 174000 |
| 2026-02-01 | 9 | 1591000 | 0 | 0 | 176778 |
| 2026-03-01 | 12 | 2288000 | 2 | 16.67 | 190667 |
| 2026-04-01 | 14 | 2336000 | 3 | 21.43 | 166857 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
