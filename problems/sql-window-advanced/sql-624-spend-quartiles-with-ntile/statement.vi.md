# Chia nhóm chi tiêu với NTILE

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. Khách được chia thành bốn nhóm chi tiêu có số người bằng nhau cho chiến dịch loyalty.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | mã khách |
| `spend_90d` | INTEGER | chi tiêu 90 ngày qua (VND) |

## Yêu cầu

- `quartile`: `NTILE(4)` trên khách sắp theo `spend_90d` **giảm dần** rồi `customer_id` tăng dần: 1 = nhóm chi nhiều nhất. Khi số khách không chia hết cho 4, các nhóm đầu có thêm một khách.
- `tier`: 1 → `'Gold'`, 2 → `'Silver'`, 3 → `'Bronze'`, 4 → `'Basic'`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |
| 2 | `spend_90d` | chi tiêu |
| 3 | `quartile` | 1-4 |
| 4 | `tier` | Gold / Silver / Bronze / Basic |

**Sắp xếp:** Theo `quartile`, `spend_90d` giảm dần, rồi `customer_id`.

## Kết quả mẫu trên dữ liệu ví dụ (11/11 dòng)

| customer_id | spend_90d | quartile | tier |
|---|---|---|---|
| 9 | 2450000 | 1 | Gold |
| 4 | 2100000 | 1 | Gold |
| 3 | 1850000 | 1 | Gold |
| 8 | 1750000 | 2 | Silver |
| 6 | 1300000 | 2 | Silver |
| 1 | 1100000 | 2 | Silver |
| 11 | 1100000 | 3 | Bronze |
| 5 | 1000000 | 3 | Bronze |
| 10 | 850000 | 3 | Bronze |
| 7 | 800000 | 4 | Basic |
| 2 | 700000 | 4 | Basic |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
