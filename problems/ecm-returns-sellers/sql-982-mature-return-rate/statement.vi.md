# Tỷ lệ hoàn trả công bằng

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Hoàn trả và chất lượng seller** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Khách được trả hàng trong 30 ngày kể từ khi nhận. Hôm nay là 30/6/2026. Một đồng nghiệp báo cáo hoàn trả "giảm mạnh trong tháng 6". Thực ra khách của tháng 6 chưa đi hết 30 ngày.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `category` | TEXT | ngành hàng |
| `delivered_date` | DATE | ngày giao, NULL nếu chưa giao |

**`returns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `return_id` | INTEGER | kiện hàng trả |
| `order_id` | INTEGER | đơn hàng; có thể xuất hiện hai lần (hai kiện) |
| `return_date` | DATE | ngày yêu cầu trả |

## Yêu cầu

- Chỉ giữ đơn **đã chín** (mature): giao chậm nhất ngày **31/5/2026**, để đủ trọn 30 ngày.
- `returned_orders` = số đơn có ít nhất một lần trả trong 30 ngày kể từ khi giao (tính cả ngày thứ 30). Đếm đơn, không đếm kiện.
- `return_rate_pct` = `returned_orders` / `delivered_orders` × 100, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | ngành hàng |
| 2 | `delivered_orders` | số đơn đã giao và đã chín |
| 3 | `returned_orders` | số đơn trả đúng hạn |
| 4 | `return_rate_pct` | tỷ lệ hoàn trả |

**Sắp xếp:** Theo `return_rate_pct` giảm dần, rồi `category` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| category | delivered_orders | returned_orders | return_rate_pct |
|---|---|---|---|
| Home | 14 | 5 | 35.71 |
| Fashion | 12 | 3 | 25 |
| Electronics | 13 | 3 | 23.08 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
