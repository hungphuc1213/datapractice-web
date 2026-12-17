# Số đơn mua mỗi ngày với dãy ngày

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. Biểu đồ theo ngày phải có đủ mọi ngày từ 2026-03-01 đến 2026-03-14, kể cả ngày không có đơn mua nào.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event_time` | TIMESTAMP | thời điểm sự kiện |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase' |

## Yêu cầu

- Mỗi ngày một dòng từ **2026-03-01 đến 2026-03-14** (14 dòng), tạo bằng `generate_series`.
- `purchases`: số sự kiện purchase trong ngày (0 nếu không có); `buyers`: số người khác nhau mua trong ngày (0 nếu không có).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `day` | ngày |
| 2 | `purchases` | số sự kiện purchase |
| 3 | `buyers` | số người mua khác nhau |

**Sắp xếp:** Theo `day` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (14/14 dòng)

| day | purchases | buyers |
|---|---|---|
| 2026-03-01 | 0 | 0 |
| 2026-03-02 | 0 | 0 |
| 2026-03-03 | 0 | 0 |
| 2026-03-04 | 0 | 0 |
| 2026-03-05 | 0 | 0 |
| 2026-03-06 | 0 | 0 |
| 2026-03-07 | 0 | 0 |
| 2026-03-08 | 0 | 0 |
| 2026-03-09 | 0 | 0 |
| 2026-03-10 | 2 | 1 |
| 2026-03-11 | 0 | 0 |
| 2026-03-12 | 2 | 1 |
| 2026-03-13 | 0 | 0 |
| 2026-03-14 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
