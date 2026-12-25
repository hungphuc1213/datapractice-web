# Roll rate giữa các nhóm nợ

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Rủi ro tín dụng và chất lượng khoản vay** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Team thu hồi nợ cần tín hiệu sớm: trong mỗi nhóm nợ, bao nhiêu phần trở xấu hơn ở tháng kế tiếp?

## Dữ liệu

**`loan_status`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | INTEGER | khoản vay |
| `month_end` | DATE | cuối tháng; liên tục cho đến khi khoản vay đóng |
| `dpd` | INTEGER | số ngày quá hạn |
| `outstanding` | BIGINT | dư nợ (VND) |

## Yêu cầu

- Các nhóm: `0 current` (0), `1 1-30`, `2 31-60`, `3 61-90`. Khoản trên 90 ngày không thể xấu thêm nhóm nào nữa: bỏ ra.
- Chỉ giữ các dòng khoản vay có **tháng kế tiếp** trong dữ liệu.
- `rolled_balance` = dư nợ của khoản vay rơi vào nhóm xấu hơn ở tháng sau (0 khi không có). `roll_rate_pct` = `rolled_balance` / `balance` × 100, 2 chữ số, tính theo dư nợ tháng **bắt đầu**.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `bucket` | nhóm ban đầu |
| 2 | `balance` | dư nợ được quan sát |
| 3 | `rolled_balance` | dư nợ trở xấu hơn |
| 4 | `roll_rate_pct` | roll rate |

**Sắp xếp:** Theo `bucket` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| bucket | balance | rolled_balance | roll_rate_pct |
|---|---|---|---|
| 0 current | 1198000000 | 223000000 | 18.61 |
| 1 1-30 | 872000000 | 180000000 | 20.64 |
| 2 31-60 | 742000000 | 244000000 | 32.88 |
| 3 61-90 | 392000000 | 66000000 | 16.84 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
