# Phễu hồ sơ vay

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Quyết định cho vay và scorecard** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Sales nói điều kiện duyệt quá chặt. Risk nói khách bỏ đi sau khi được duyệt vì quy trình chậm. Phễu hồ sơ sẽ cho biết ai đúng ở từng kênh.

## Dữ liệu

**`applications`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `application_id` | INTEGER | hồ sơ |
| `channel` | TEXT | kênh |
| `applied_date` | DATE | ngày nộp |
| `decision` | TEXT | 'approved', 'rejected' hoặc 'pending' |
| `amount` | BIGINT | số tiền xin vay (VND) |
| `disbursed_date` | DATE | ngày giải ngân, NULL nếu chưa |

## Yêu cầu

- `approval_rate_pct` = số duyệt / số hồ sơ **đã có quyết định** (duyệt + từ chối) × 100, 2 chữ số. Hồ sơ pending chưa có quyết định.
- `take_up_rate_pct` = số giải ngân / số **được duyệt** × 100, 2 chữ số.
- `avg_days_to_cash` = số ngày trung bình từ lúc nộp đến lúc giải ngân, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `applications` | số hồ sơ nhận |
| 3 | `approval_rate_pct` | tỷ lệ duyệt |
| 4 | `take_up_rate_pct` | tỷ lệ nhận vay |
| 5 | `avg_days_to_cash` | số ngày đến khi giải ngân |

**Sắp xếp:** Theo `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| channel | applications | approval_rate_pct | take_up_rate_pct | avg_days_to_cash |
|---|---|---|---|---|
| Branch | 20 | 66.67 | 90 | 5.3 |
| Mobile app | 25 | 77.78 | 85.71 | 4.3 |
| Partner | 19 | 58.33 | 71.43 | 4.6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
