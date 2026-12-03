# Mix effect: tỷ lệ chung giảm dù từng nhóm đều tăng

> Khóa: **KPI Metrics** · Chủ đề: **Phân tích biến động KPI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ShopNest, một sàn thương mại điện tử giả lập. Mỗi sáng đội kinh doanh xem lại các KPI e-commerce chính của những ngày trước.

## Dữ liệu

**`weekly_traffic`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week` | DATE | thứ Hai của tuần |
| `device` | TEXT | 'mobile' hoặc 'desktop' |
| `sessions` | INTEGER | số phiên |
| `orders` | INTEGER | số đơn |

## Yêu cầu

- Mỗi tuần và thiết bị một dòng, **cộng thêm** mỗi tuần một dòng device = `'ALL'` cho tổng.
- `conversion_rate` = orders / sessions × 100 (2 chữ số); với `'ALL'` dùng tổng đơn / tổng phiên.
- `session_share` = số phiên của dòng / số phiên của tuần × 100 (2 chữ số; 100 với `'ALL'`).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | tuần |
| 2 | `device` | thiết bị hoặc 'ALL' |
| 3 | `sessions` | số phiên |
| 4 | `orders` | số đơn |
| 5 | `conversion_rate` | số đơn trên 100 phiên |
| 6 | `session_share` | % số phiên của tuần |

**Sắp xếp:** Theo `week`, rồi `device` A→Z ('ALL' đứng đầu).

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| week | device | sessions | orders | conversion_rate | session_share |
|---|---|---|---|---|---|
| 2026-06-01 | ALL | 833 | 30 | 3.6 | 100 |
| 2026-06-01 | desktop | 493 | 25 | 5.07 | 59.18 |
| 2026-06-01 | mobile | 340 | 5 | 1.47 | 40.82 |
| 2026-06-08 | ALL | 1277 | 41 | 3.21 | 100 |
| 2026-06-08 | desktop | 474 | 27 | 5.7 | 37.12 |
| 2026-06-08 | mobile | 803 | 14 | 1.74 | 62.88 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
