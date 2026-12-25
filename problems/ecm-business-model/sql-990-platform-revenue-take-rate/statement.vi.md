# Doanh thu nền tảng và take rate

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Bán lẻ online kiếm tiền thế nào** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Lumo Mart vừa bán hàng của mình (1P) vừa cho seller khác bán (3P). Với 1P, toàn bộ giá bán là doanh thu; với 3P, chỉ hoa hồng là doanh thu.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `category` | TEXT | ngành hàng |
| `model` | TEXT | '1P' hoặc '3P' |
| `amount` | INTEGER | giá trị đơn (VND) |
| `commission_pct` | INTEGER | hoa hồng tính theo %, NULL với 1P |
| `status` | TEXT | 'delivered' hoặc 'cancelled' |

## Yêu cầu

- Chỉ dùng đơn `delivered`.
- `platform_revenue` = `amount` với 1P, `amount` × `commission_pct` / 100 với 3P, 0 chữ số thập phân.
- `take_rate_pct` = hoa hồng 3P / giá trị đơn **3P** × 100, 2 chữ số. NULL khi ngành hàng không có đơn 3P.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | ngành hàng |
| 2 | `gmv` | giá trị đã giao, 1P + 3P |
| 3 | `platform_revenue` | doanh thu của nền tảng |
| 4 | `take_rate_pct` | take rate trên 3P |

**Sắp xếp:** Theo `category` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| category | gmv | platform_revenue | take_rate_pct |
|---|---|---|---|
| Beauty | 10300000 | 3321000 | 6.82 |
| Books | 6330000 | 4140100 | 10.62 |
| Electronics | 5140000 | 2107800 | 10.02 |
| Home | 6940000 | 1955900 | 10.84 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
