# Pareto lý do hoàn trả

> Khóa: **E-commerce & Retail Analytics** · Chủ đề: **Hoàn trả và chất lượng seller** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Quý này team vận hành chỉ đủ sức xử lý hai nguyên nhân hoàn trả. Bảng Pareto cho biết nguyên nhân nào tốn tiền nhất.

## Dữ liệu

**`returns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `return_id` | INTEGER | lượt trả |
| `reason` | TEXT | lý do khách chọn, có thể NULL |
| `refund_amount` | INTEGER | tiền hoàn (VND) |

## Yêu cầu

- Lý do bị thiếu ghi là `Unknown`, không được bỏ.
- `share_pct` = tỷ trọng trên tổng **số tiền** hoàn, 2 chữ số.
- `cumulative_pct` = tỷ trọng cộng dồn từ số tiền lớn nhất đến nhỏ nhất, 2 chữ số. Dòng cuối bằng 100.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `reason` | lý do |
| 2 | `returns` | số lượt trả |
| 3 | `refunded` | số tiền hoàn |
| 4 | `share_pct` | % số tiền |
| 5 | `cumulative_pct` | % cộng dồn |

**Sắp xếp:** Theo `refunded` giảm dần, rồi `reason` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| reason | returns | refunded | share_pct | cumulative_pct |
|---|---|---|---|---|
| Wrong size | 19 | 9030000 | 43.62 | 43.62 |
| Damaged | 7 | 3530000 | 17.05 | 60.68 |
| Not as described | 7 | 3530000 | 17.05 | 77.73 |
| Changed mind | 5 | 3270000 | 15.8 | 93.53 |
| Unknown | 3 | 980000 | 4.73 | 98.26 |
| Late | 2 | 360000 | 1.74 | 100 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
