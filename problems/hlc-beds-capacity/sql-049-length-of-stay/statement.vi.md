# Số ngày nằm viện so với mức chuẩn

> Khóa: **Healthcare Analytics** · Chủ đề: **Giường bệnh và số ngày nằm viện** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Chỉ vài ca nằm rất lâu cũng đủ kéo trung bình của cả một thủ thuật lên. Hãy đặt cạnh nhau trung bình, trung vị và số ngày giường vượt mức chuẩn.

## Dữ liệu

**`stays`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stay_id` | INTEGER | đợt nằm viện |
| `procedure` | TEXT | lý do nằm viện |
| `admitted_on` | DATE | ngày nhập viện |
| `discharged_on` | DATE | ngày xuất viện, NULL khi bệnh nhân còn nằm |

**`benchmarks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `procedure` | TEXT | lý do nằm viện |
| `expected_days` | INTEGER | số ngày nằm viện thông thường |

## Yêu cầu

- Chỉ xét bệnh nhân đã xuất viện. Số ngày nằm viện (LOS) = ngày xuất viện − ngày nhập viện; vào và ra trong cùng một ngày tính là **1**.
- `alos` = LOS trung bình, 2 chữ số. `median_los` = trung vị (`PERCENTILE_CONT`), 1 chữ số.
- `long_stays` = số đợt nằm lâu hơn **hai lần** số ngày dự kiến. `excess_days` = tổng số ngày vượt mức dự kiến (không âm).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `procedure` | lý do nằm viện |
| 2 | `stays` | số đợt đã xuất viện |
| 3 | `alos` | số ngày nằm viện trung bình |
| 4 | `median_los` | trung vị số ngày nằm viện |
| 5 | `expected_days` | mức chuẩn |
| 6 | `long_stays` | số đợt nằm lâu bất thường |
| 7 | `excess_days` | số ngày giường vượt chuẩn |

**Sắp xếp:** Theo `excess_days` giảm dần, rồi `procedure`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| procedure | stays | alos | median_los | expected_days | long_stays | excess_days |
|---|---|---|---|---|---|---|
| Hip replacement | 12 | 9.08 | 8 | 7 | 2 | 34 |
| Appendectomy | 9 | 5.78 | 5 | 3 | 4 | 28 |
| Childbirth | 13 | 3.08 | 3 | 2 | 2 | 18 |
| Pneumonia | 9 | 6.44 | 5 | 6 | 1 | 12 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
