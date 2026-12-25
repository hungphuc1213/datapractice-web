# Bằng cùng tháng năm trước

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Dự báo nhu cầu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Quạt bán vào mùa hè, máy sưởi bán vào mùa đông. Cách dự báo đơn giản nhất cho các sản phẩm này là lấy cùng tháng năm trước. Hãy đo xem nó tốt đến đâu trong năm 2026.

## Dữ liệu

**`monthly_sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | TEXT | sản phẩm |
| `month` | DATE | ngày đầu tháng; năm 2025 thiếu một số tháng |
| `units` | INTEGER | số lượng bán |

## Yêu cầu

- Dự báo của một tháng 2026 = `units` của **cùng tháng năm 2025**.
- Chỉ giữ các tháng 2026 có giá trị đó. Không thay tháng bị thiếu bằng 0.
- `wape_pct` = tổng |dự báo − thực tế| / tổng thực tế × 100 trên các tháng này, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | sản phẩm |
| 2 | `months_compared` | số tháng có dự báo |
| 3 | `actual_units` | thực tế |
| 4 | `forecast_units` | dự báo |
| 5 | `wape_pct` | WAPE |

**Sắp xếp:** Theo `sku` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| sku | months_compared | actual_units | forecast_units | wape_pct |
|---|---|---|---|---|
| Fan | 6 | 1657 | 1475 | 11.47 |
| Heater | 5 | 863 | 771 | 13.21 |
| Rice | 5 | 1621 | 1380 | 14.87 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
