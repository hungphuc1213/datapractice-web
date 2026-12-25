# Activation rate theo nguồn đăng ký

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Activation và mức độ sử dụng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Người dùng tạo dự án **và** mời đồng đội ngay trong tuần đầu thường ở lại. Team gọi đó là activation. Nguồn nào mang về người dùng đạt activation?

## Dữ liệu

**`users`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `signed_up_at` | TIMESTAMP | thời điểm đăng ký |
| `source` | TEXT | nguồn của người dùng |

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event` | TEXT | 'create_project' hoặc 'invite_teammate'; có thể xảy ra nhiều lần |
| `event_at` | TIMESTAMP | thời điểm xảy ra |

## Yêu cầu

- Dữ liệu kết thúc ngày 2026-06-30. Chỉ xét người dùng đã có đủ 7 ngày: đăng ký **trước** 2026-06-24.
- `activated` = cả hai sự kiện xảy ra trong vòng 7 ngày (7 × 24 giờ) sau khi đăng ký.
- `activation_pct` = số người activated / số đăng ký × 100, 1 chữ số. Người dùng không có sự kiện nào vẫn nằm trong mẫu số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `source` | nguồn |
| 2 | `signups` | số đăng ký đã đủ một tuần |
| 3 | `activated` | số người đạt activation |
| 4 | `activation_pct` | activation rate |

**Sắp xếp:** Theo `source` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| source | signups | activated | activation_pct |
|---|---|---|---|
| Ads | 17 | 2 | 11.8 |
| Referral | 10 | 1 | 10 |
| Search | 15 | 7 | 46.7 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
