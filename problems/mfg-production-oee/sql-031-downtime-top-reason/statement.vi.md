# Nguyên nhân dừng máy lớn nhất mỗi chuyền

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Sản xuất và OEE** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Tháng này đội bảo trì chỉ xử lý được một vấn đề mỗi chuyền. Nguyên nhân nào làm mất nhiều phút nhất?

## Dữ liệu

**`stops`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stop_id` | INTEGER | lần dừng |
| `line` | TEXT | chuyền |
| `reason` | TEXT | nguyên nhân |
| `stop_date` | DATE | ngày |
| `minutes` | INTEGER | thời lượng (phút) |

## Yêu cầu

- Bỏ qua `Planned maintenance`: đó không phải tổn thất cần sửa.
- `top_reason` = nguyên nhân chiếm nhiều **phút** nhất trên chuyền. Bằng nhau thì lấy tên đứng trước theo bảng chữ cái.
- `share_pct` = số phút của nó / tổng số phút được tính của chuyền × 100, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `line` | chuyền |
| 2 | `top_reason` | nguyên nhân lớn nhất |
| 3 | `stops` | số lần dừng |
| 4 | `minutes` | số phút mất |
| 5 | `share_pct` | tỷ trọng trong chuyền |

**Sắp xếp:** Theo `line` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| line | top_reason | stops | minutes | share_pct |
|---|---|---|---|---|
| Line 1 | Changeover | 3 | 67 | 33.8 |
| Line 2 | Breakdown | 3 | 145 | 35.6 |
| Line 3 | Changeover | 4 | 270 | 79.2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
