# Vùng × danh mục với ROLLUP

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

- Chỉ giao dịch **không bị trả hàng**.
- Doanh thu (tổng amount) theo vùng và danh mục, cộng thêm **một dòng tổng phụ cho mỗi vùng** và **một dòng tổng chung**.
- Dòng tổng phụ ghi `category = 'All categories'`; dòng tổng chung ghi `region = 'All regions'` và `category = 'All categories'`. Dùng `GROUPING()` để phân biệt dòng tổng với dữ liệu thật.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | vùng hoặc 'All regions' |
| 2 | `category` | danh mục hoặc 'All categories' |
| 3 | `revenue` | tổng amount |

**Sắp xếp:** Vùng A→Z, trong mỗi vùng danh mục A→Z và tổng phụ của vùng ở cuối; dòng tổng chung ở cuối cùng (`ORDER BY GROUPING(region), region, GROUPING(category), category`).

## Kết quả mẫu trên dữ liệu ví dụ (12/12 dòng)

| region | category | revenue |
|---|---|---|
| Central | Laptops | 26000000 |
| Central | Phones | 29750000 |
| Central | All categories | 55750000 |
| North | Laptops | 14750000 |
| North | Phones | 8250000 |
| North | All categories | 23000000 |
| South | Accessories | 15000000 |
| South | Audio | 26250000 |
| South | Laptops | 11000000 |
| South | Phones | 40000000 |
| South | All categories | 92250000 |
| All regions | All categories | 171000000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
