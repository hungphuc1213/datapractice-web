# Do giá hay do lượng? Tách chênh lệch chi phí

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Chi phí, BOM và yield** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Nguyên liệu tốn hơn kế hoạch. Phòng mua hàng và xưởng đổ lỗi cho nhau. Hãy tách chênh lệch cho từng nguyên liệu.

## Dữ liệu

**`standards`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `material` | TEXT | nguyên liệu |
| `kg_per_unit` | NUMERIC(10,2) | số kg chuẩn mỗi xe |
| `std_price` | INTEGER | giá chuẩn mỗi kg (VND) |

**`purchases`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `purchase_id` | INTEGER | lần mua |
| `material` | TEXT | nguyên liệu |
| `kg` | INTEGER | số kg mua và đã dùng |
| `price_per_kg` | INTEGER | giá mua mỗi kg (VND) |

**`production`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week` | TEXT | tuần |
| `units` | INTEGER | số xe làm ra |

## Yêu cầu

- `standard_cost` = số xe thực sự làm ra × kg chuẩn × giá chuẩn.
- `price_variance` = chi phí thực tế − kg thực tế × giá chuẩn.
- `usage_variance` = (kg thực tế − kg chuẩn cho số xe đã làm) × giá chuẩn. Tất cả 0 chữ số; dương = đắt hơn kế hoạch.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `material` | nguyên liệu |
| 2 | `actual_cost` | chi phí thực tế |
| 3 | `standard_cost` | chi phí chuẩn |
| 4 | `price_variance` | phần do giá |
| 5 | `usage_variance` | phần do lượng |

**Sắp xếp:** Theo `material` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| material | actual_cost | standard_cost | price_variance | usage_variance |
|---|---|---|---|---|
| Aluminium | 188640000 | 189000000 | -5760000 | 5400000 |
| Paint | 13694000 | 14000000 | 334000 | -640000 |
| Rubber | 27088000 | 25200000 | -2000 | 1890000 |
| Steel tube | 43393000 | 47250000 | -1670000 | -2187000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
