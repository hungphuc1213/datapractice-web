# Chênh lệch lương: theo cấp bậc và toàn công ty

> Khóa: **HR & People Analytics** · Chủ đề: **Hiệu suất và lương thưởng** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Một tờ báo hỏi về chênh lệch lương giữa nam và nữ. Một con số duy nhất sẽ gây hiểu lầm. Hãy chuẩn bị chênh lệch theo từng cấp bậc và, ở dòng cuối, cho toàn công ty.

## Dữ liệu

**`employees`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | INTEGER | mã nhân viên |
| `level` | TEXT | cấp bậc |
| `gender` | TEXT | 'F' hoặc 'M' |
| `salary` | INTEGER | lương tháng (VND) |

## Yêu cầu

- `gap_pct` = (trung bình nam − trung bình nữ) / trung bình nam × 100, tính từ trung bình chưa làm tròn, 1 chữ số.
- `avg_women` và `gap_pct` là NULL khi cấp bậc không có nữ.
- Dòng cuối là `All levels`, tính từ **toàn bộ nhân viên**, không tính từ trung bình của các cấp bậc.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `level` | cấp bậc hoặc All levels |
| 2 | `women` | số nữ |
| 3 | `men` | số nam |
| 4 | `avg_women` | lương trung bình của nữ |
| 5 | `avg_men` | lương trung bình của nam |
| 6 | `gap_pct` | chênh lệch |

**Sắp xếp:** Cấp bậc A→Z, `All levels` ở cuối.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| level | women | men | avg_women | avg_men | gap_pct |
|---|---|---|---|---|---|
| Analyst | 11 | 10 | 26090909 | 26140000 | 0.2 |
| Junior | 14 | 7 | 20078571 | 20142857 | 0.3 |
| Lead | 0 | 5 | NULL | 50720000 | NULL |
| Senior | 8 | 14 | 35412500 | 37964286 | 6.7 |
| All levels | 33 | 36 | 25800000 | 32986111 | 21.8 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
