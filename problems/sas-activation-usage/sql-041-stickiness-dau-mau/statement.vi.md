# Người dùng quay lại thường xuyên không? DAU / MAU

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Activation và mức độ sử dụng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Monthly active users ở gói nào cũng đẹp. Đội sản phẩm muốn biết một người dùng điển hình thật sự dùng ứng dụng bao nhiêu ngày trong tháng.

## Dữ liệu

**`activity`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `plan` | TEXT | gói của người dùng |
| `activity_date` | DATE | ngày trong tháng 6/2026 |
| `area` | TEXT | khu vực trong ứng dụng; một người có thể có nhiều dòng mỗi ngày |

## Yêu cầu

- `mau` = số người dùng khác nhau có hoạt động trong tháng 6.
- `avg_dau` = số người dùng khác nhau trung bình mỗi ngày trên **cả 30 ngày** của tháng 6, 2 chữ số. Ngày không có hoạt động tính là 0.
- `stickiness_pct` = DAU trung bình (chưa làm tròn) / MAU × 100, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `plan` | gói |
| 2 | `mau` | số người dùng hoạt động trong tháng |
| 3 | `avg_dau` | số người dùng hoạt động trung bình mỗi ngày |
| 4 | `stickiness_pct` | DAU / MAU |

**Sắp xếp:** Theo `stickiness_pct` giảm dần, rồi `plan`.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| plan | mau | avg_dau | stickiness_pct |
|---|---|---|---|
| Business | 7 | 3.83 | 54.8 |
| Team | 13 | 5.8 | 44.6 |
| Free | 16 | 1.8 | 11.3 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
