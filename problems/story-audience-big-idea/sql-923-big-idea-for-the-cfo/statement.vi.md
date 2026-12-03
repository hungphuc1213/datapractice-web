# Một big idea cho CFO

> Khóa: **Data Storytelling** · Chủ đề: **Audience & big idea** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Mango Shop, một nhà bán lẻ thời trang giả lập bán qua website, app và hai sàn TMĐT. CFO chỉ có năm phút và muốn một big idea: doanh thu thật sự đến từ đâu, và đang rò rỉ ở đâu?

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `order_date` | DATE | ngày đặt |
| `channel` | TEXT | kênh bán |
| `amount` | BIGINT | giá trị đơn (VND) |
| `is_refunded` | BOOLEAN | đơn đã bị hoàn tiền |

## Yêu cầu

- Theo `channel`: `orders` (mọi đơn), `net_revenue` = tổng `amount` của các đơn **không** bị hoàn tiền.
- `net_share` = net revenue của kênh / net revenue của mọi kênh × 100 (2 chữ số).
- `refund_rate` = số đơn hoàn tiền / mọi đơn của kênh × 100, tính theo **số đơn**, không theo tiền (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh bán |
| 2 | `orders` | mọi đơn |
| 3 | `net_revenue` | doanh thu trừ đơn hoàn |
| 4 | `net_share` | % tổng net revenue |
| 5 | `refund_rate` | % đơn bị hoàn |

**Sắp xếp:** Theo `net_revenue` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| channel | orders | net_revenue | net_share | refund_rate |
|---|---|---|---|---|
| Marketplace B | 18 | 11840000 | 43.1 | 5.56 |
| App | 17 | 9370000 | 34.11 | 11.76 |
| Marketplace A | 7 | 3710000 | 13.51 | 14.29 |
| Website | 8 | 2550000 | 9.28 | 50 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
