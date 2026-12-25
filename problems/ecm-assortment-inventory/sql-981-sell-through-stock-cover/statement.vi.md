# Sell-through và số tuần tồn kho

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Danh mục hàng và tồn kho** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Category manager lên kế hoạch nhập hàng dựa trên 4 tuần gần nhất (2 đến 29/3/2026). Có sản phẩm sắp hết, có sản phẩm nằm im trong kho.

## Dữ liệu

**`inventory`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | TEXT | mã sản phẩm |
| `category` | TEXT | ngành hàng |
| `opening_stock` | INTEGER | số lượng ngày 2/3, trước khi bán |
| `received` | INTEGER | số lượng nhập trong 4 tuần |

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sale_date` | DATE | ngày bán |
| `sku` | TEXT | mã sản phẩm |
| `units` | INTEGER | số lượng bán |

## Yêu cầu

- Mỗi `sku` trong `inventory` một dòng, kể cả sản phẩm không bán được (`units_sold` = 0).
- `sell_through_pct` = số bán / (`opening_stock` + `received`) × 100, 2 chữ số.
- `weeks_of_cover` = tồn cuối kỳ / lượng bán trung bình tuần, 1 chữ số. Trung bình luôn tính trên **4 tuần**. NULL khi không bán được.
- `stock_status`: `no sales`, còn lại là `reorder` (dưới 2 tuần), `overstock` (trên 12 tuần) hoặc `ok`. So sánh bằng số chưa làm tròn.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | sản phẩm |
| 2 | `units_sold` | số lượng bán |
| 3 | `sell_through_pct` | % hàng có sẵn đã bán |
| 4 | `weeks_of_cover` | số tuần tồn kho còn đủ bán |
| 5 | `stock_status` | nhãn hành động |

**Sắp xếp:** Theo `sku` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (12/12 dòng)

| sku | units_sold | sell_through_pct | weeks_of_cover | stock_status |
|---|---|---|---|---|
| SKU-01 | 94 | 34.81 | 7.5 | ok |
| SKU-02 | 0 | 0 | NULL | no sales |
| SKU-03 | 135 | 63.68 | 2.3 | ok |
| SKU-04 | 39 | 37.14 | 6.8 | ok |
| SKU-05 | 0 | 0 | NULL | no sales |
| SKU-06 | 0 | 0 | NULL | no sales |
| SKU-07 | 65 | 34.76 | 7.5 | ok |
| SKU-08 | 46 | 83.64 | 0.8 | reorder |
| SKU-09 | 214 | 84.92 | 0.7 | reorder |
| SKU-10 | 69 | 34.85 | 7.5 | ok |
| SKU-11 | 0 | 0 | NULL | no sales |
| SKU-12 | 18 | 33.96 | 7.8 | ok |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
