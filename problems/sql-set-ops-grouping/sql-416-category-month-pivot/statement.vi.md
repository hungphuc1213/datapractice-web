# Pivot danh mục × tháng

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`. Tài chính cần quý 1/2026 dạng bảng pivot: mỗi danh mục một dòng, mỗi tháng một cột.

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

- Chỉ giao dịch **không bị trả**, trong tháng 1-3/2026.
- Các cột `jan`, `feb`, `mar`: doanh thu của danh mục trong tháng đó, bằng **0** (không phải NULL) khi tháng đó không bán được.
- `q1_total`: tổng ba tháng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | danh mục |
| 2 | `jan` | doanh thu tháng 1 |
| 3 | `feb` | doanh thu tháng 2 |
| 4 | `mar` | doanh thu tháng 3 |
| 5 | `q1_total` | doanh thu tháng 1-3 |

**Sắp xếp:** Theo `category` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| category | jan | feb | mar | q1_total |
|---|---|---|---|---|
| Accessories | 5250000 | 0 | 6750000 | 12000000 |
| Audio | 4000000 | 0 | 35750000 | 39750000 |
| Laptops | 0 | 22750000 | 17250000 | 40000000 |
| Phones | 27000000 | 14500000 | 22750000 | 64250000 |
| Wearables | 15000000 | 0 | 0 | 15000000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
