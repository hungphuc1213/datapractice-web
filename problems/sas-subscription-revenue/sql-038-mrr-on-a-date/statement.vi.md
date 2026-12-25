# MRR tại ngày 30/6

> Khóa: **SaaS & Product Analytics** · Chủ đề: **Doanh thu thuê bao và MRR** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Ban điều hành tháng nào cũng hỏi một câu: hiện giờ chúng ta có bao nhiêu doanh thu định kỳ? Có khách trả theo tháng, có khách trả trước cả năm.

## Dữ liệu

**`subscriptions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sub_id` | INTEGER | thuê bao |
| `account` | TEXT | tài khoản khách hàng (mỗi tài khoản một thuê bao) |
| `plan` | TEXT | 'Starter', 'Team' hoặc 'Business' |
| `billing` | TEXT | 'monthly' hoặc 'yearly' |
| `seats` | INTEGER | số seat trả tiền |
| `price_per_seat` | INTEGER | giá mỗi seat cho một kỳ thanh toán (VND) |
| `start_date` | DATE | ngày bắt đầu |
| `end_date` | DATE | ngày đầu tiên không còn quyền dùng, NULL khi chưa có ngày kết thúc |

## Yêu cầu

- Chỉ tính thuê bao đang hoạt động vào ngày **2026-06-30**: bắt đầu vào hoặc trước ngày đó, và `end_date` để trống hoặc **sau** ngày đó.
- MRR của thuê bao trả theo năm = số seat × giá / 12.
- `arpa` = MRR / số tài khoản. `mrr` và `arpa` lấy 0 chữ số thập phân.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `plan` | gói |
| 2 | `accounts` | số tài khoản đang hoạt động |
| 3 | `mrr` | doanh thu định kỳ hằng tháng (VND) |
| 4 | `arpa` | MRR trung bình mỗi tài khoản (VND) |

**Sắp xếp:** Theo `plan` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| plan | accounts | mrr | arpa |
|---|---|---|---|
| Business | 5 | 28280000 | 5656000 |
| Starter | 11 | 14660000 | 1332727 |
| Team | 11 | 16100000 | 1463636 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
