# MRR tăng nhờ đâu?

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Doanh thu thuê bao và MRR** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). MRR tăng nhẹ. Cùng một con số ròng đó có thể là một tháng khỏe mạnh, cũng có thể là tháng nhiều khách rời đi. Hãy tách thay đổi của từng tháng thành năm loại biến động.

## Dữ liệu

**`account_mrr`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | ngày đầu tháng |
| `account` | TEXT | tài khoản khách hàng |
| `mrr` | INTEGER | MRR trong tháng (nghìn VND); không có dòng nào khi tài khoản không trả tiền |

## Yêu cầu

- Mỗi tháng từ 02 đến 06/2026 một dòng, so với tháng liền trước. Loại biến động không xảy ra thì ghi 0.
- `new_mrr`: tài khoản trả tiền **lần đầu tiên**. `reactivation_mrr`: trước đây từng trả, tháng trước không trả, nay trả lại.
- `expansion_mrr` / `contraction_mrr`: trả tiền ở cả hai tháng và số tiền tăng / giảm. `churned_mrr`: tháng trước có trả, tháng này không. Tất cả đều là số dương.
- `net_new_mrr` = new + reactivation + expansion − contraction − churned.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | tháng |
| 2 | `new_mrr` | từ khách lần đầu |
| 3 | `reactivation_mrr` | từ khách quay lại |
| 4 | `expansion_mrr` | phần tăng của khách hiện có |
| 5 | `contraction_mrr` | phần giảm của khách hiện có |
| 6 | `churned_mrr` | MRR của khách rời đi |
| 7 | `net_new_mrr` | thay đổi ròng |

**Sắp xếp:** Theo `month`.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| month | new_mrr | reactivation_mrr | expansion_mrr | contraction_mrr | churned_mrr | net_new_mrr |
|---|---|---|---|---|---|---|
| 2026-02-01 | 2500 | 0 | 500 | 4500 | 6600 | -8100 |
| 2026-03-01 | 7700 | 3500 | 4100 | 1900 | 0 | 13400 |
| 2026-04-01 | 7800 | 0 | 2600 | 1900 | 8400 | 100 |
| 2026-05-01 | 11500 | 3600 | 1400 | 2200 | 0 | 14300 |
| 2026-06-01 | 5400 | 3000 | 8800 | 300 | 4800 | 12100 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
