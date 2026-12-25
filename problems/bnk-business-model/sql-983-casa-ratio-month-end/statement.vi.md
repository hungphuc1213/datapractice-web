# Tỷ lệ CASA cuối tháng

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Ngân hàng kiếm tiền thế nào** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). CASA (current account, savings account) là tiền gửi khách có thể rút bất cứ lúc nào. Ngân hàng trả lãi rất thấp cho nguồn vốn này, nên ban lãnh đạo theo dõi tỷ trọng của nó trong tổng tiền gửi mỗi tháng.

## Dữ liệu

**`daily_balances`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `balance_date` | DATE | ngày chụp số dư (không phải ngày nào cũng có) |
| `account_id` | INTEGER | tài khoản; không còn xuất hiện sau khi đóng |
| `product` | TEXT | 'current', 'demand_savings' hoặc 'term' |
| `balance` | BIGINT | số dư ngày đó (VND) |

## Yêu cầu

- Mỗi tháng chỉ dùng **ngày chụp cuối cùng có dữ liệu** của tháng đó, chung một ngày cho mọi tài khoản.
- `casa_balance` = `current` + `demand_savings`; `total_deposits` = mọi sản phẩm.
- `casa_ratio_pct` = `casa_balance` / `total_deposits` × 100, 2 chữ số. `month` = ngày đầu tháng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | ngày đầu tháng |
| 2 | `casa_balance` | tiền gửi không kỳ hạn |
| 3 | `total_deposits` | tổng tiền gửi |
| 4 | `casa_ratio_pct` | tỷ lệ CASA |

**Sắp xếp:** Theo `month` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| month | casa_balance | total_deposits | casa_ratio_pct |
|---|---|---|---|
| 2026-01-01 | 431000000 | 524000000 | 82.25 |
| 2026-02-01 | 400000000 | 474000000 | 84.39 |
| 2026-03-01 | 420000000 | 490000000 | 85.71 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
