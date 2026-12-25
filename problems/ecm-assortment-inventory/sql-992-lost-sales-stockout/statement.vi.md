# Cái giá của kệ hàng trống

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Danh mục hàng và tồn kho** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Khi hết hàng, bảng bán hàng ghi 0, trông như không ai cần. Bộ phận mua hàng muốn ước lượng doanh thu bị mất từ 1 đến 14/6/2026.

## Dữ liệu

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | TEXT | sản phẩm |
| `price` | INTEGER | giá bán (VND) |

**`daily_stock`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | TEXT | sản phẩm |
| `day` | DATE | ngày |
| `units_sold` | INTEGER | số bán; có thể bằng 0 dù còn hàng |
| `in_stock` | INTEGER | 1 = có hàng cả ngày, 0 = hết hàng |

## Yêu cầu

- `avg_daily_demand` = trung bình `units_sold` của những ngày **còn hàng**, tính cả ngày bán được 0, 2 chữ số.
- `lost_units` = nhu cầu trung bình (chưa làm tròn) × số ngày hết hàng, 1 chữ số; `lost_revenue` = kết quả đó × `price`, 0 chữ số.
- Chỉ lấy sản phẩm hết hàng ít nhất một ngày. Sản phẩm **chưa từng** có hàng thì không biết nhu cầu: trả về NULL, không phải 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | sản phẩm |
| 2 | `days_out` | số ngày hết hàng |
| 3 | `avg_daily_demand` | nhu cầu mỗi ngày còn hàng |
| 4 | `lost_units` | số lượng mất |
| 5 | `lost_revenue` | doanh thu mất (VND) |

**Sắp xếp:** Theo `lost_revenue` giảm dần, NULL ở cuối, rồi `sku` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| sku | days_out | avg_daily_demand | lost_units | lost_revenue |
|---|---|---|---|---|
| SKU-05 | 6 | 8.63 | 51.8 | 26392500 |
| SKU-04 | 2 | 4.58 | 9.2 | 2658333 |
| SKU-03 | 1 | 4.38 | 4.4 | 2630769 |
| SKU-01 | 14 | NULL | NULL | NULL |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
