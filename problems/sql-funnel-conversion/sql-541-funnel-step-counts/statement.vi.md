# Số người ở từng bước phễu

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event_time` | TIMESTAMP | thời điểm sự kiện |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase' |

## Yêu cầu

- Mỗi bước của phễu một dòng, theo thứ tự phễu, với `step_no` từ 1 đến 5.
- `users`: số **người dùng khác nhau** đã có sự kiện đó ít nhất một lần (một người có thể có một sự kiện nhiều lần).
- Bước không ai đạt tới vẫn hiện với giá trị 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step_no` | 1-5 |
| 2 | `step` | tên sự kiện |
| 3 | `users` | số người dùng khác nhau |

**Sắp xếp:** Theo `step_no` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| step_no | step | users |
|---|---|---|
| 1 | visit | 9 |
| 2 | view_product | 6 |
| 3 | add_to_cart | 5 |
| 4 | checkout | 2 |
| 5 | purchase | 2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
