# Phân loại ABC theo Pareto

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. Bộ phận mua hàng phân loại sản phẩm theo quy tắc Pareto (ABC).

## Dữ liệu

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product_id` | INTEGER | mã sản phẩm |
| `revenue` | INTEGER | doanh thu quý trước (VND) |

## Yêu cầu

- Sắp sản phẩm theo `revenue` giảm dần, rồi `product_id` tăng dần.
- `cum_share`: tổng lũy kế doanh thu theo thứ tự đó (**từng dòng một**: sản phẩm bằng doanh thu không dùng chung giá trị) / tổng doanh thu × 100, làm tròn 2 chữ số.
- `abc_class`: `'A'` khi cum_share ≤ 80, `'B'` khi ≤ 95, còn lại `'C'` (dùng tỉ lệ chưa làm tròn).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | mã sản phẩm |
| 2 | `revenue` | doanh thu |
| 3 | `cum_share` | % lũy kế, 2 chữ số |
| 4 | `abc_class` | A / B / C |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `product_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (10/10 dòng)

| product_id | revenue | cum_share | abc_class |
|---|---|---|---|
| 2 | 90000000 | 28.21 | A |
| 4 | 90000000 | 56.43 | A |
| 3 | 35000000 | 67.4 | A |
| 1 | 20000000 | 73.67 | A |
| 5 | 20000000 | 79.94 | A |
| 8 | 20000000 | 86.21 | B |
| 9 | 20000000 | 92.48 | B |
| 6 | 8000000 | 94.98 | B |
| 7 | 8000000 | 97.49 | C |
| 10 | 8000000 | 100 | C |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
