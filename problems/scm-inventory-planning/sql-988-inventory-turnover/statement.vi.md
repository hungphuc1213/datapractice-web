# Vòng quay tồn kho và số ngày tồn

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Hoạch định tồn kho** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Vela Express lưu kho cho một chuỗi tạp hóa. Khách hàng muốn biết đồng vốn của họ quay nhanh thế nào qua kho trong quý 1/2026 (90 ngày).

## Dữ liệu

**`stock_snapshots`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `snapshot_date` | DATE | cuối tháng, từ 31/12/2025 đến 31/3/2026 |
| `category` | TEXT | ngành hàng |
| `stock_value` | BIGINT | giá trị tồn **theo giá vốn** (VND) |

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sale_date` | DATE | ngày bán; bảng có cả ngày ngoài quý 1 |
| `category` | TEXT | ngành hàng |
| `units` | INTEGER | số lượng bán |
| `unit_price` | INTEGER | giá bán (VND) |
| `unit_cost` | INTEGER | giá vốn (VND) |

## Yêu cầu

- `cogs` = `units` × `unit_cost` của các lần bán từ 1/1 đến 31/3/2026.
- `avg_stock_value` = trung bình của **bốn** ảnh chụp cuối tháng (hiển thị 0 chữ số thập phân).
- `turnover` = `cogs` / tồn trung bình, 2 chữ số; `days_on_hand` = 90 × tồn trung bình / `cogs`, 1 chữ số. Dùng tồn trung bình chưa làm tròn.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | ngành hàng |
| 2 | `cogs` | giá vốn hàng bán |
| 3 | `avg_stock_value` | tồn kho trung bình |
| 4 | `turnover` | số vòng quay |
| 5 | `days_on_hand` | số ngày tồn |

**Sắp xếp:** Theo `turnover` tăng dần, rồi `category` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| category | cogs | avg_stock_value | turnover | days_on_hand |
|---|---|---|---|---|
| Snacks | 24391000 | 14900000 | 1.64 | 55 |
| Household | 74679000 | 29800000 | 2.51 | 35.9 |
| Beverage | 73479000 | 26950000 | 2.73 | 33 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
