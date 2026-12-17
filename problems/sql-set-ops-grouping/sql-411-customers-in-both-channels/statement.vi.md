# Khách mua ở cả hai kênh

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`. Đội loyalty cần danh sách khách đa kênh.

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

- Trả về mỗi khách có **ít nhất một giao dịch online và ít nhất một giao dịch tại cửa hàng** (tính cả giao dịch bị trả), mỗi khách một dòng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |

**Sắp xếp:** Theo `customer_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| customer_id |
|---|
| 3 |
| 4 |
| 10 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
