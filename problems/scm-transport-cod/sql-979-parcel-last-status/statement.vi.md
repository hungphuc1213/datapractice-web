# Giao lại hay trả về?

> Khóa: **Supply Chain & Logistics Analytics** · Chủ đề: **Chi phí vận chuyển và COD** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Mỗi kiện được giao tối đa 3 lần, sau đó trả về seller. Mỗi sáng, hub cần chia ba nhóm: đã giao, giao lại, gửi trả.

## Dữ liệu

**`attempts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `attempt_id` | INTEGER | lần giao |
| `parcel_id` | INTEGER | kiện hàng |
| `hub` | TEXT | hub |
| `attempt_no` | INTEGER | 1, 2 hoặc 3 |
| `outcome` | TEXT | 'delivered' hoặc 'failed' |
| `fail_reason` | TEXT | lý do, NULL khi giao được |

## Yêu cầu

- Trạng thái của kiện là kết quả lần giao **cuối cùng**.
- `to_return` = lần cuối thất bại và đó là lần 3; `to_retry` = lần cuối thất bại nhưng chưa đến lần 3.
- `attempts_per_parcel` = số lần giao / số kiện, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hub` | hub |
| 2 | `parcels` | số kiện |
| 3 | `delivered` | đã giao |
| 4 | `to_return` | gửi trả |
| 5 | `to_retry` | giao lại |
| 6 | `attempts_per_parcel` | số lần giao mỗi kiện |

**Sắp xếp:** Theo `hub` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| hub | parcels | delivered | to_return | to_retry | attempts_per_parcel |
|---|---|---|---|---|---|
| Da Nang | 12 | 10 | 0 | 2 | 1.42 |
| Ha Noi | 13 | 12 | 0 | 1 | 1.38 |
| Ho Chi Minh | 10 | 10 | 0 | 0 | 1.4 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
