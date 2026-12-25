# Seat trả tiền mà không ai dùng

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Hiệu quả tăng trưởng và định giá** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Tháng sau là kỳ gia hạn hợp đồng. Khách sẽ nhận ra nếu họ trả tiền cho những seat không ai dùng. Hãy tìm các tài khoản này trước khi họ đòi giảm hợp đồng.

## Dữ liệu

**`accounts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | TEXT | tài khoản khách hàng |
| `seats` | INTEGER | số seat trả tiền |
| `price_per_seat` | INTEGER | giá mỗi seat một tháng (nghìn VND) |

**`logins`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | TEXT | tài khoản khách hàng |
| `user_id` | INTEGER | người dùng |
| `login_date` | DATE | ngày đăng nhập; một người có thể có nhiều dòng |

## Yêu cầu

- `seats_used` = số người dùng **khác nhau** có đăng nhập trong 30 ngày gần nhất (2026-06-01 đến 2026-06-30).
- `utilisation_pct` = seat đang dùng / số seat × 100, 1 chữ số. Tài khoản không có lượt đăng nhập nào thì bằng 0.
- `action`: từ 90% → `Offer more seats`; dưới 50% → `Downgrade risk`; còn lại `Healthy`.
- `unused_mrr` = số seat không dùng × giá mỗi seat.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `account` | tài khoản |
| 2 | `seats` | số seat trả tiền |
| 3 | `seats_used` | số seat đang dùng |
| 4 | `utilisation_pct` | tỷ lệ sử dụng seat |
| 5 | `action` | hành động đề xuất |
| 6 | `unused_mrr` | MRR của seat không dùng (nghìn VND) |

**Sắp xếp:** Theo `unused_mrr` giảm dần, rồi `account`.

## Kết quả mẫu trên dữ liệu ví dụ (11/11 dòng)

| account | seats | seats_used | utilisation_pct | action | unused_mrr |
|---|---|---|---|---|---|
| A03 | 16 | 0 | 0 | Downgrade risk | 2560 |
| A08 | 17 | 3 | 17.6 | Downgrade risk | 1400 |
| A05 | 22 | 17 | 77.3 | Healthy | 1050 |
| A01 | 15 | 12 | 80 | Healthy | 600 |
| A06 | 10 | 6 | 60 | Healthy | 480 |
| A11 | 14 | 11 | 78.6 | Healthy | 480 |
| A02 | 14 | 12 | 85.7 | Healthy | 420 |
| A09 | 16 | 12 | 75 | Healthy | 400 |
| A10 | 6 | 4 | 66.7 | Healthy | 200 |
| A04 | 5 | 4 | 80 | Healthy | 90 |
| A07 | 7 | 7 | 100 | Offer more seats | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
