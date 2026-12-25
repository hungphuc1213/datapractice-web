# Phân nhóm RFM cho team CRM

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Giữ chân khách hàng và CRM** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Team CRM muốn nhắn mỗi nhóm khách một kiểu. Hãy gán nhóm cho từng khách, tính tới 30/6/2026.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `customer_id` | INTEGER | khách hàng |
| `order_date` | DATE | ngày đặt; một số sau 30/6 |
| `amount` | INTEGER | giá trị đơn (VND) |
| `status` | TEXT | 'completed' hoặc 'cancelled' |

## Yêu cầu

- Dùng đơn `completed` đến hết ngày 2026-06-30.
- `recency_days` = số ngày từ đơn cuối đó đến 2026-06-30.
- `segment`: tối đa 90 ngày và ít nhất 5 đơn → `Champion`; tối đa 90 ngày → `Active`; ít nhất 5 đơn → `At risk`; còn lại → `Lost`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | khách hàng |
| 2 | `recency_days` | số ngày từ đơn cuối |
| 3 | `frequency` | số đơn |
| 4 | `monetary` | tổng giá trị |
| 5 | `segment` | nhóm |

**Sắp xếp:** Theo `customer_id`.

## Kết quả mẫu trên dữ liệu ví dụ (15/20 dòng)

| customer_id | recency_days | frequency | monetary | segment |
|---|---|---|---|---|
| 1 | 50 | 2 | 590000 | Active |
| 2 | 35 | 6 | 2700000 | Champion |
| 3 | 171 | 5 | 2480000 | At risk |
| 4 | 154 | 6 | 2550000 | At risk |
| 5 | 1 | 1 | 550000 | Active |
| 6 | 33 | 2 | 900000 | Active |
| 7 | 90 | 5 | 1860000 | Champion |
| 8 | 296 | 2 | 1110000 | Lost |
| 9 | 6 | 3 | 1700000 | Active |
| 10 | 90 | 5 | 2830000 | Champion |
| 11 | 27 | 5 | 2360000 | Champion |
| 12 | 98 | 1 | 740000 | Lost |
| 13 | 182 | 1 | 230000 | Lost |
| 14 | 176 | 3 | 1780000 | Lost |
| 15 | 18 | 5 | 2680000 | Champion |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
