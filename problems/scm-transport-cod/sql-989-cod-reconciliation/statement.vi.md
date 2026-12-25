# Đối soát COD theo đơn vị vận chuyển

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Chi phí vận chuyển và COD** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Với COD (thu hộ tiền mặt), đơn vị vận chuyển thu tiền tại cửa rồi chuyển lại sau, có khi chia nhiều lần. Finance muốn biết đơn vị nào còn giữ tiền.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `carrier` | TEXT | đơn vị vận chuyển |
| `status` | TEXT | 'delivered' hoặc 'returned' |
| `cod_amount` | INTEGER | tiền cần thu tại cửa (VND) |

**`remittances`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `remittance_id` | INTEGER | lần chuyển tiền về Finance |
| `order_id` | INTEGER | đơn hàng; có thể chuyển nhiều lần |
| `amount` | INTEGER | số tiền chuyển (VND) |

## Yêu cầu

- Chỉ đơn `delivered` mới phải nộp tiền: đơn hoàn về không thu được đồng nào.
- `cod_due` = tiền phải nộp; `cod_received` = toàn bộ tiền đã chuyển cho các đơn đó.
- `outstanding` = `cod_due` − `cod_received`; `open_orders` = số đơn chưa nộp đủ, kể cả đơn chưa chuyển lần nào.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `carrier` | đơn vị vận chuyển |
| 2 | `cod_due` | tiền phải nộp |
| 3 | `cod_received` | tiền đã nhận |
| 4 | `outstanding` | còn thiếu |
| 5 | `open_orders` | số đơn chưa nộp đủ |

**Sắp xếp:** Theo `outstanding` giảm dần, rồi `carrier` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| carrier | cod_due | cod_received | outstanding | open_orders |
|---|---|---|---|---|
| RedVan | 5540000 | 3140000 | 2400000 | 4 |
| FastGo | 5700000 | 4080000 | 1620000 | 5 |
| ViaPost | 5770000 | 4910000 | 860000 | 3 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
