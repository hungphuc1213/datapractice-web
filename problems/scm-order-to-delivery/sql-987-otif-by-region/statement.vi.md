# Giao đúng hạn và đủ hàng (OTIF)

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Từ đơn hàng đến giao hàng** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Khách hàng bán lẻ đánh giá Vela Express bằng OTIF: một đơn chỉ đạt khi **mọi** dòng hàng đến đủ số lượng, chậm nhất vào ngày đã hẹn. Trễ một thùng là hỏng cả đơn.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `region` | TEXT | khu vực giao |
| `promised_date` | DATE | ngày hẹn giao |

**`order_lines`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `line_no` | INTEGER | dòng hàng |
| `qty_ordered` | INTEGER | số lượng đặt |

**`shipments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `shipment_id` | INTEGER | chuyến giao |
| `order_id` | INTEGER | đơn hàng |
| `line_no` | INTEGER | dòng hàng được giao; có thể chia nhiều chuyến |
| `delivered_date` | DATE | ngày giao |
| `qty_delivered` | INTEGER | số lượng giao |

## Yêu cầu

- Một dòng đạt khi tổng số lượng giao **không trễ hơn** `promised_date`, cộng mọi chuyến, đủ `qty_ordered`.
- Đơn chỉ đạt OTIF khi **mọi** dòng đều đạt. Dòng chưa có chuyến giao nào là không đạt.
- `otif_pct` = số đơn OTIF / mọi đơn × 100, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | khu vực |
| 2 | `orders` | tổng số đơn |
| 3 | `otif_orders` | số đơn đạt OTIF |
| 4 | `otif_pct` | tỷ lệ OTIF |

**Sắp xếp:** Theo `otif_pct` tăng dần (tệ nhất trước), rồi `region` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| region | orders | otif_orders | otif_pct |
|---|---|---|---|
| Central | 10 | 4 | 40 |
| North | 13 | 7 | 53.85 |
| South | 11 | 6 | 54.55 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
