# NPL ratio theo quy tắc khách hàng

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Rủi ro tín dụng và chất lượng khoản vay** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Một khoản vay thành nợ xấu (NPL) khi quá hạn trên 90 ngày. Sen Bank còn áp dụng quy tắc theo khách hàng: khi một khoản vay của khách là nợ xấu thì **mọi** khoản vay của khách đó đều là nợ xấu.

## Dữ liệu

**`loans`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | INTEGER | khoản vay |
| `customer_id` | INTEGER | khách vay |
| `product` | TEXT | sản phẩm vay |
| `outstanding` | BIGINT | dư nợ gốc (VND) |
| `days_past_due` | INTEGER | số ngày quá hạn hôm nay |

## Yêu cầu

- Khoản vay là nợ xấu khi **bất kỳ** khoản vay nào của cùng khách có `days_past_due` **lớn hơn 90** (đúng 90 thì chưa).
- `npl_outstanding` = dư nợ của các khoản nợ xấu.
- `npl_ratio_pct` = `npl_outstanding` / `outstanding` × 100, tính theo **số tiền**, không theo số khoản vay, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | sản phẩm vay |
| 2 | `outstanding` | tổng dư nợ |
| 3 | `npl_outstanding` | dư nợ xấu |
| 4 | `npl_ratio_pct` | tỷ lệ nợ xấu |

**Sắp xếp:** Theo `npl_ratio_pct` giảm dần, rồi `product` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| product | outstanding | npl_outstanding | npl_ratio_pct |
|---|---|---|---|
| Consumer loan | 2291000000 | 654000000 | 28.55 |
| Credit card | 2467000000 | 679000000 | 27.52 |
| Mortgage | 2048000000 | 111000000 | 5.42 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
