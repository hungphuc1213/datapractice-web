# Phần sửa hàng bị giấu: rolled yield

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Chất lượng và SPC** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Cuối cùng chiếc xe nào cũng đạt. Nhưng bao nhiêu chiếc đi qua cả ba công đoạn mà không phải sửa?

## Dữ liệu

**`inspections`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `unit_id` | INTEGER | chiếc xe |
| `model` | TEXT | dòng xe |
| `step` | TEXT | 'Weld', 'Paint' hoặc 'Assembly' |
| `attempt` | INTEGER | 1 = lần kiểm tra đầu, từ 2 = sau khi sửa |
| `result` | TEXT | 'pass' hoặc 'fail' |

## Yêu cầu

- First-pass yield của một công đoạn = số xe đạt ở lần 1 / số xe được kiểm tra tại công đoạn đó.
- `rty_pct` = **tích** của ba first-pass yield × 100, 1 chữ số.
- `weakest_step` = công đoạn có first-pass yield thấp nhất (bằng nhau: đứng trước theo bảng chữ cái), `weakest_fpy_pct` = yield của nó theo %, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `model` | dòng xe |
| 2 | `rty_pct` | rolled throughput yield |
| 3 | `weakest_step` | công đoạn yếu nhất |
| 4 | `weakest_fpy_pct` | first-pass yield của nó |

**Sắp xếp:** Theo `model` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| model | rty_pct | weakest_step | weakest_fpy_pct |
|---|---|---|---|
| City | 79.5 | Paint | 87.5 |
| Mountain | 57.7 | Assembly | 74.3 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
