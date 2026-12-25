# Kết quả A/B test kèm guardrail

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Thử nghiệm marketing** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Hai thử nghiệm đã kết thúc. Hãy báo cáo chỉ số chính (conversion) và guardrail (hoàn tiền) trong cùng một bảng.

## Dữ liệu

**`visitors`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `visitor_id` | INTEGER | khách ghé thăm |
| `experiment` | TEXT | thử nghiệm |
| `variant` | TEXT | 'A' hoặc 'B' |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `visitor_id` | INTEGER | khách; có người đặt hai đơn |
| `amount` | INTEGER | giá trị đơn (VND) |
| `refunded` | INTEGER | 1 = đã hoàn tiền |

## Yêu cầu

- `cvr_pct` = số khách có ít nhất một đơn / **tất cả** khách × 100, 2 chữ số. Đơn đã hoàn tiền vẫn được tính ở đây.
- `refund_rate_pct` = số đơn hoàn tiền / số đơn × 100, 2 chữ số.
- `kept_revenue_per_visitor` = giá trị các đơn **không** bị hoàn / tất cả khách, 0 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | thử nghiệm |
| 2 | `variant` | phiên bản |
| 3 | `visitors` | số khách |
| 4 | `buyers` | số khách có đơn |
| 5 | `cvr_pct` | conversion |
| 6 | `refund_rate_pct` | guardrail |
| 7 | `kept_revenue_per_visitor` | doanh thu giữ lại mỗi khách |

**Sắp xếp:** Theo `experiment`, rồi `variant`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| experiment | variant | visitors | buyers | cvr_pct | refund_rate_pct | kept_revenue_per_visitor |
|---|---|---|---|---|---|---|
| Bundle offer | A | 44 | 11 | 25 | 7.69 | 97727 |
| Bundle offer | B | 60 | 16 | 26.67 | 33.33 | 101167 |
| Short form | A | 60 | 14 | 23.33 | 9.52 | 101833 |
| Short form | B | 57 | 17 | 29.82 | 52.38 | 68070 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
