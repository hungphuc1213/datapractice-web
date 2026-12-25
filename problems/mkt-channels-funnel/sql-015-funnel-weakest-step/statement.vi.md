# Tìm bước yếu nhất của phễu

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Kênh marketing và phễu chuyển đổi** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Shop biết 2% khách ghé thăm có mua hàng, nhưng không biết số còn lại rời đi ở đâu. Hãy dựng phễu từ log sự kiện.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `event_id` | INTEGER | sự kiện |
| `session_id` | INTEGER | phiên truy cập |
| `event_type` | TEXT | 'visit', 'product', 'cart' hoặc 'order'; một bước có thể lặp lại trong cùng một phiên |
| `event_time` | TIMESTAMP | thời điểm |

## Yêu cầu

- Thứ tự bước: 1 visit, 2 product, 3 cart, 4 order.
- `sessions` đếm mỗi phiên **một lần** ở mỗi bước.
- `step_rate_pct` = số phiên của bước này / số phiên của bước **liền trước** × 100, 1 chữ số. `lost` = số phiên mất đi so với bước trước. Cả hai NULL ở bước 1.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step_no` | 1 đến 4 |
| 2 | `step` | tên bước |
| 3 | `sessions` | số phiên tới bước này |
| 4 | `step_rate_pct` | tỷ lệ so với bước trước |
| 5 | `lost` | số phiên bị mất |

**Sắp xếp:** Theo `step_no`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| step_no | step | sessions | step_rate_pct | lost |
|---|---|---|---|---|
| 1 | visit | 75 | NULL | NULL |
| 2 | product | 54 | 72 | 21 |
| 3 | cart | 27 | 50 | 27 |
| 4 | order | 16 | 59.3 | 11 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
