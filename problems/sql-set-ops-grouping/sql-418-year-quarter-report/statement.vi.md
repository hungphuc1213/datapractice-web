# Báo cáo theo năm và quý

> Khóa: **Intermediate SQL** · Chủ đề: **Set operations & GROUP BY nâng cao** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`. Báo cáo hội đồng quản trị cho doanh thu theo quý, tổng phụ theo năm và tổng của cả giai đoạn.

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

- Chỉ giao dịch **không bị trả**.
- `period`: dạng `'2025-Q3'` cho dòng quý, `'2025 total'` cho dòng năm và `'Grand total'` cho dòng cuối.
- `revenue`: tổng amount; `share_pct`: revenue / doanh thu cả giai đoạn × 100, làm tròn 1 chữ số.
- Dùng `ROLLUP (year, quarter)` với year và quarter lấy từ `EXTRACT`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `period` | YYYY-Qn / YYYY total / Grand total |
| 2 | `revenue` | tổng amount |
| 3 | `share_pct` | % của cả giai đoạn, 1 chữ số |

**Sắp xếp:** Theo năm, các quý của năm rồi dòng tổng năm; dòng tổng chung cuối cùng (`ORDER BY g_yr, yr, g_qtr, qtr`).

## Kết quả mẫu trên dữ liệu ví dụ (7/7 dòng)

| period | revenue | share_pct |
|---|---|---|
| 2025-Q2 | 31500000 | 18.4 |
| 2025-Q3 | 34250000 | 20 |
| 2025-Q4 | 65000000 | 38 |
| 2025 total | 130750000 | 76.5 |
| 2026-Q1 | 40250000 | 23.5 |
| 2026 total | 40250000 | 23.5 |
| Grand total | 171000000 | 100 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
