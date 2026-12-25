# Số liệu tồn kho có đáng tin không?

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Hoạch định tồn kho** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Đêm qua kho được kiểm đếm bằng tay. Quản lý hài lòng vì chênh lệch ròng gần bằng 0. Có thể chỉ là thừa và thiếu triệt tiêu nhau.

## Dữ liệu

**`stock_count`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `location_id` | INTEGER | vị trí kệ |
| `zone` | TEXT | khu vực |
| `sku` | TEXT | sản phẩm |
| `system_units` | INTEGER | số lượng trên hệ thống |
| `counted_units` | INTEGER | số lượng đếm được |
| `unit_cost` | INTEGER | giá vốn một đơn vị (VND) |

## Yêu cầu

- `accuracy_pct` = số vị trí có hai con số **bằng nhau** / mọi vị trí × 100, 2 chữ số.
- `net_variance` = tổng (đếm được − hệ thống) × `unit_cost`. Có thể âm.
- `gross_variance` = tổng chênh lệch **tuyệt đối** × `unit_cost`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `zone` | khu vực |
| 2 | `locations` | số vị trí đã đếm |
| 3 | `accuracy_pct` | vị trí không sai lệch |
| 4 | `net_variance` | giá trị ròng (VND) |
| 5 | `gross_variance` | giá trị tuyệt đối (VND) |

**Sắp xếp:** Theo `gross_variance` giảm dần, rồi `zone` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| zone | locations | accuracy_pct | net_variance | gross_variance |
|---|---|---|---|---|
| Zone A | 10 | 30 | 6990000 | 7830000 |
| Zone C | 9 | 66.67 | 5310000 | 6930000 |
| Zone B | 11 | 54.55 | -1610000 | 2510000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
