# Khách rời bỏ với EXCEPT

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`. Khách mua trong năm 2025 nhưng chưa mua gì trong năm 2026 gọi là khách **rời bỏ** (lapsed).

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

- Chỉ giao dịch **không bị trả hàng** mới được tính là mua.
- Trả về các khách có giao dịch không bị trả trong năm 2025 và **không có** giao dịch không bị trả nào trong 2026, mỗi khách một dòng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |

**Sắp xếp:** Theo `customer_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| customer_id |
|---|
| 3 |
| 7 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
