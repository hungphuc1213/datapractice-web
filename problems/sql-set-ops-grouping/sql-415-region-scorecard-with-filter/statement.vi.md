# Bảng điểm vùng với FILTER

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`.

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

- Theo vùng, trong một lần duyệt bảng `sales`:
- `net_revenue`: tổng amount của giao dịch **không bị trả**;
- `online_revenue`: tổng amount của giao dịch online không bị trả (0 nếu không có);
- `online_share`: online_revenue / net_revenue × 100, làm tròn 1 chữ số;
- `return_rate`: số giao dịch bị trả / tổng số giao dịch × 100 (theo số lượng, không theo tiền), làm tròn 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | vùng |
| 2 | `net_revenue` | doanh thu không bị trả |
| 3 | `online_revenue` | doanh thu online không bị trả |
| 4 | `online_share` | % online, 1 chữ số |
| 5 | `return_rate` | % giao dịch bị trả, 1 chữ số |

**Sắp xếp:** Theo `region` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| region | net_revenue | online_revenue | online_share | return_rate |
|---|---|---|---|---|
| Central | 68000000 | 45750000 | 67.3 | 27.3 |
| North | 48750000 | 27750000 | 56.9 | 0 |
| South | 58250000 | 50250000 | 86.3 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
