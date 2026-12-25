# Nhiễm khuẩn trên 1.000 ngày đặt catheter

> Khóa: **Healthcare Analytics** · Chủ đề: **Chất lượng và an toàn người bệnh** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). ICU có nhiều ca nhiễm khuẩn catheter nhất, và cũng có nhiều bệnh nhân đặt catheter nhất. Muốn so sánh công bằng thì phải chia cho số ngày có nguy cơ.

## Dữ liệu

**`line_days`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | tháng |
| `ward` | TEXT | khoa |
| `line_days` | INTEGER | tổng số ngày bệnh nhân có đặt catheter |

**`infections`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `case_id` | INTEGER | ca |
| `ward` | TEXT | khoa |
| `detected_on` | DATE | ngày phát hiện |
| `status` | TEXT | 'confirmed' hoặc 'suspected' |

## Yêu cầu

- Tính cho cả quý 2 (ba tháng). Chỉ đếm ca `confirmed`.
- `rate_per_1000` = số ca / số ngày đặt catheter × 1.000, 2 chữ số. Khoa không có ca nào thì bằng 0.
- `note`: dưới 500 ngày đặt catheter → `Too few line days`; tỷ lệ (chưa làm tròn) trên 2 → `Above target`; còn lại `On target`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ward` | khoa |
| 2 | `line_days` | số ngày có nguy cơ |
| 3 | `infections` | số ca nhiễm khuẩn đã xác nhận |
| 4 | `rate_per_1000` | số ca trên 1.000 ngày đặt catheter |
| 5 | `note` | ghi chú đọc số |

**Sắp xếp:** Theo `ward` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| ward | line_days | infections | rate_per_1000 | note |
|---|---|---|---|---|
| ICU | 1701 | 7 | 4.12 | Above target |
| Internal | 1176 | 2 | 1.7 | On target |
| Maternity | 127 | 0 | 0 | Too few line days |
| Surgery | 1174 | 3 | 2.56 | Above target |
| Urology | 213 | 1 | 4.69 | Too few line days |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
