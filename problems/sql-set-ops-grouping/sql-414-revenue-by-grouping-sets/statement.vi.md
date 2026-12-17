# Một query, ba cách chia

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`. Dashboard cần doanh thu theo kênh, theo vùng và tổng, từ một query duy nhất.

## Dữ liệu

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sale_id` | INTEGER | mã giao dịch |
| `sale_date` | DATE | ngày bán |
| `customer_id` | INTEGER | khách hàng |
| `region` | TEXT | 'North', 'Central' hoặc 'South' |
| `channel` | TEXT | 'online' hoặc 'store' |
| `category` | TEXT | danh mục sản phẩm |
| `amount` | INTEGER | giá trị giao dịch (VND) |
| `returned` | BOOLEAN | true khi hàng bị trả lại |

## Yêu cầu

- Chỉ giao dịch **không bị trả hàng**.
- Dùng `GROUPING SETS ((channel), (region), ())`.
- `breakdown`: `'channel'`, `'region'` hoặc `'total'`; `value`: tên kênh hoặc vùng, hoặc `'All'` ở dòng tổng.
- `revenue`: tổng amount; `sales`: số giao dịch.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `breakdown` | channel / region / total |
| 2 | `value` | tên kênh hoặc vùng, hoặc 'All' |
| 3 | `revenue` | tổng amount |
| 4 | `sales` | số giao dịch |

**Sắp xếp:** Theo `breakdown`, rồi `value` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| breakdown | value | revenue | sales |
|---|---|---|---|
| channel | online | 78500000 | 10 |
| channel | store | 92500000 | 9 |
| region | Central | 55750000 | 5 |
| region | North | 23000000 | 5 |
| region | South | 92250000 | 9 |
| total | All | 171000000 | 19 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
