# Tỷ lệ thanh toán thành công theo ngân hàng

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Thanh toán và gian lận** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Thanh toán thất bại vì hai loại lý do rất khác nhau: khách hàng (không đủ tiền, sai mã) hoặc hệ thống (timeout, lỗi). Chỉ loại thứ hai là việc ta phải sửa.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | INTEGER | lần thử thanh toán |
| `order_id` | INTEGER | đơn hàng; có thể thử nhiều lần |
| `bank` | TEXT | ngân hàng |
| `status` | TEXT | 'success' hoặc 'failed' |
| `failure_reason` | TEXT | 'timeout', 'system_error', 'insufficient_funds', 'wrong_otp'; NULL khi thành công |

## Yêu cầu

- `success_rate_pct` = số lần thành công / **mọi lần thử** × 100, 2 chữ số.
- `technical_fail_pct` = số lần thất bại do `timeout` hoặc `system_error` / **mọi lần thử** × 100, 2 chữ số.
- `order_success_pct` = số đơn khác nhau có ít nhất một lần thành công ở ngân hàng này / số đơn khác nhau đã thử ở ngân hàng này × 100, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `bank` | ngân hàng |
| 2 | `attempts` | số lần thử |
| 3 | `success_rate_pct` | thành công theo lần thử |
| 4 | `technical_fail_pct` | lỗi hệ thống |
| 5 | `order_success_pct` | thành công theo đơn |

**Sắp xếp:** Theo `success_rate_pct` tăng dần (tệ nhất trước), rồi `bank` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| bank | attempts | success_rate_pct | technical_fail_pct | order_success_pct |
|---|---|---|---|---|
| Bank B | 27 | 59.26 | 25.93 | 66.67 |
| Bank C | 20 | 90 | 10 | 93.75 |
| Bank A | 28 | 96.43 | 3.57 | 95.24 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
