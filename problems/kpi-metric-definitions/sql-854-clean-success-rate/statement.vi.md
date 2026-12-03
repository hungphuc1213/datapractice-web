# Success rate loại bỏ giao dịch test và thử lại

> Khóa: **KPI Metrics** · Chủ đề: **Định nghĩa metric chuẩn** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipPay, một ví điện tử giả lập. Đội thanh toán báo cáo tỷ lệ thành công của từng merchant tích hợp mỗi ngày.

## Dữ liệu

**`payment_attempts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `attempt_id` | INTEGER | mã lần thử |
| `request_id` | TEXT | yêu cầu thanh toán; lần thử lại dùng cùng mã |
| `merchant` | TEXT | merchant |
| `status` | TEXT | 'success' hoặc 'failed' |
| `is_test` | BOOLEAN | giao dịch test nội bộ |

## Yêu cầu

- Loại giao dịch test.
- Đếm **yêu cầu thanh toán**, không phải lần thử: một yêu cầu thành công nếu có ít nhất một lần thử thành công.
- Theo merchant: `requests`, `successful`, `success_rate` = successful / requests × 100 (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `merchant` | merchant |
| 2 | `requests` | số yêu cầu thanh toán |
| 3 | `successful` | số yêu cầu thành công |
| 4 | `success_rate` | % thành công |

**Sắp xếp:** Theo `merchant` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| merchant | requests | successful | success_rate |
|---|---|---|---|
| BookHub | 9 | 9 | 100 |
| CoffeeKing | 6 | 4 | 66.67 |
| GoRide | 6 | 4 | 66.67 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
