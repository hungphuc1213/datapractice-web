# Việc chia 50/50 có đúng không?

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Thử nghiệm marketing** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Trước khi đọc kết quả thử nghiệm, phải kiểm tra quy mô nhóm. Cả bốn thử nghiệm đều được lên kế hoạch chia 50/50.

## Dữ liệu

**`experiment_groups`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `experiment` | TEXT | thử nghiệm |
| `variant` | TEXT | 'A' hoặc 'B' |
| `visitors` | INTEGER | số khách được phân vào |

## Yêu cầu

- `z_score` = (khách ở B − một nửa tổng số khách) / √(tổng số khách × 0,25), 2 chữ số.
- `status` = `Broken split` khi **độ lớn** của `z_score` trên 3, ngược lại `OK`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | thử nghiệm |
| 2 | `visitors_a` | số khách ở A |
| 3 | `visitors_b` | số khách ở B |
| 4 | `z_score` | độ lệch so với chia đều |
| 5 | `status` | OK hoặc Broken split |

**Sắp xếp:** Theo `experiment` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| experiment | visitors_a | visitors_b | z_score | status |
|---|---|---|---|---|
| Checkout text | 1663 | 1737 | 1.27 | OK |
| Free gift | 2516 | 2784 | 3.68 | Broken split |
| Homepage banner | 2168 | 1932 | -3.69 | Broken split |
| Product video | 3544 | 3756 | 2.48 | OK |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
