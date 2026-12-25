# Chiến dịch thật sự tạo thêm bao nhiêu người mua?

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Attribution và incrementality** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Ở mỗi chiến dịch, một phần khách ngẫu nhiên không nhận được gì (nhóm holdout). Hãy so hai nhóm để biết chiến dịch tạo thêm được gì.

## Dữ liệu

**`campaign_customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | khách hàng |
| `campaign` | TEXT | chiến dịch |
| `grp` | TEXT | 'exposed' hoặc 'holdout' |
| `bought` | INTEGER | 1 = có mua trong thời gian chiến dịch, 0 = không |

## Yêu cầu

- `reached` và `buyers` chỉ đếm nhóm exposed.
- Hai tỷ lệ = số người mua / số khách của nhóm × 100, 1 chữ số.
- `incremental_buyers` = reached × (tỷ lệ exposed − tỷ lệ holdout), dùng tỷ lệ chưa làm tròn, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | chiến dịch |
| 2 | `reached` | số khách được tiếp cận |
| 3 | `buyers` | số người mua trong đó |
| 4 | `exposed_rate_pct` | tỷ lệ của nhóm exposed |
| 5 | `holdout_rate_pct` | tỷ lệ của nhóm holdout |
| 6 | `incremental_buyers` | số người mua tạo thêm |

**Sắp xếp:** Theo `campaign` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| campaign | reached | buyers | exposed_rate_pct | holdout_rate_pct | incremental_buyers |
|---|---|---|---|---|---|
| Birthday voucher | 44 | 26 | 59.1 | 35 | 10.6 |
| Free shipping | 49 | 28 | 57.1 | 32 | 12.3 |
| Win-back mail | 53 | 11 | 20.8 | 4.5 | 8.6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
