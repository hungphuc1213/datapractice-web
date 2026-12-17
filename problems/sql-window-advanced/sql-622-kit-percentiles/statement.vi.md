# Phân vị độ phổ biến của bộ nguyên liệu

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. Quản lý thực đơn so sánh từng bộ với các bộ cùng ẩm thực.

## Dữ liệu

**`kits`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `kit_id` | INTEGER | mã bộ nguyên liệu |
| `cuisine` | TEXT | ẩm thực |
| `orders` | INTEGER | số đơn tháng trước |

## Yêu cầu

- Trong mỗi ẩm thực, sắp theo `orders` tăng dần:
- `pct_rank` = `PERCENT_RANK()` (0 cho bộ thấp nhất, 1 cho bộ cao nhất; bằng nhau thì cùng giá trị), làm tròn 3 chữ số;
- `cume_dist` = `CUME_DIST()` (tỉ lệ bộ có orders ≤ orders của bộ này), làm tròn 3 chữ số;
- `top_quartile`: `'yes'` khi cume_dist > 0.75, ngược lại `'no'`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `kit_id` | mã bộ |
| 2 | `cuisine` | ẩm thực |
| 3 | `orders` | số đơn |
| 4 | `pct_rank` | PERCENT_RANK, 3 chữ số |
| 5 | `cume_dist` | CUME_DIST, 3 chữ số |
| 6 | `top_quartile` | 'yes' / 'no' |

**Sắp xếp:** Theo `cuisine`, `orders`, rồi `kit_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (12/12 dòng)

| kit_id | cuisine | orders | pct_rank | cume_dist | top_quartile |
|---|---|---|---|---|---|
| 8 | Italian | 55 | 0 | 0.333 | no |
| 11 | Italian | 120 | 0.5 | 0.667 | no |
| 10 | Italian | 200 | 1 | 1 | yes |
| 9 | Korean | 40 | 0 | 0.2 | no |
| 3 | Korean | 55 | 0.25 | 0.6 | no |
| 5 | Korean | 55 | 0.25 | 0.6 | no |
| 1 | Korean | 150 | 0.75 | 1 | yes |
| 2 | Korean | 150 | 0.75 | 1 | yes |
| 7 | Vietnamese | 55 | 0 | 0.25 | no |
| 4 | Vietnamese | 90 | 0.333 | 0.75 | no |
| 6 | Vietnamese | 90 | 0.333 | 0.75 | no |
| 12 | Vietnamese | 150 | 1 | 1 | yes |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
