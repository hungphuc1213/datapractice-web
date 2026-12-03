# Biến fact thành phép so sánh

> Khóa: **Data Storytelling** · Chủ đề: **Data storytelling là gì?** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bean Corner, một chuỗi cà phê giả lập. Báo cáo tuần chỉ liệt kê doanh thu từng cửa hàng. Một con số đứng một mình chỉ là fact; nó bắt đầu có ý nghĩa khi được so sánh với một thứ khác.

## Dữ liệu

**`store_weekly`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week_start` | DATE | thứ Hai đầu tuần (hai tuần) |
| `store` | TEXT | cửa hàng |
| `revenue` | BIGINT | doanh thu tuần (VND) |

## Yêu cầu

- Đặt hai tuần cạnh nhau cho từng cửa hàng: `this_week` (tuần sau) và `last_week` (tuần trước).
- `change_pct` = (this_week − last_week) / last_week × 100, làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | cửa hàng |
| 2 | `this_week` | doanh thu tuần sau |
| 3 | `last_week` | doanh thu tuần trước |
| 4 | `change_pct` | % thay đổi so với tuần trước |

**Sắp xếp:** Theo `change_pct` giảm dần, rồi `store` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| store | this_week | last_week | change_pct |
|---|---|---|---|
| Phu My Hung | 188876000 | 136000000 | 38.88 |
| Tan Binh | 50550000 | 40000000 | 26.38 |
| District 7 | 122757000 | 100000000 | 22.76 |
| Go Vap | 72477000 | 62000000 | 16.9 |
| Thu Duc | 80376000 | 74000000 | 8.62 |
| Hoan Kiem | 125835000 | 144000000 | -12.61 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
