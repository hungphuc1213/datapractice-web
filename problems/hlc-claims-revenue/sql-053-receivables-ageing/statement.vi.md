# Khoản phải thu đã bao nhiêu ngày?

> Khóa: **Healthcare Analytics** · Chủ đề: **Thanh toán bảo hiểm và doanh thu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bệnh viện đã cung cấp dịch vụ từ nhiều tháng trước mà vẫn chưa thu đủ tiền. Báo cáo tuổi nợ cho biết bên nào trả chậm. Có hóa đơn được trả thành nhiều lần.

## Dữ liệu

**`invoices`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `invoice_id` | INTEGER | hóa đơn |
| `payer` | TEXT | bên phải trả |
| `sent_on` | DATE | ngày gửi hóa đơn |
| `amount` | INTEGER | giá trị hóa đơn (nghìn VND) |

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | INTEGER | lần thanh toán |
| `invoice_id` | INTEGER | hóa đơn |
| `paid_on` | DATE | ngày trả |
| `amount` | INTEGER | số tiền trả (nghìn VND) |

## Yêu cầu

- Tính đến 2026-06-30. Số tiền còn nợ = giá trị hóa đơn − tổng các lần đã trả. Bỏ qua hóa đơn đã trả đủ.
- Tuổi nợ = số ngày kể từ ngày gửi hóa đơn. Các nhóm: 0–30, 31–60, 61–90 và trên 90 ngày, ghi 0 khi trống.
- `over_90_pct` = số tiền nợ trên 90 ngày / tổng số tiền còn nợ × 100, 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `payer` | bên phải trả |
| 2 | `open_amount` | số tiền còn nợ |
| 3 | `days_0_30` | đến 30 ngày |
| 4 | `days_31_60` | 31 đến 60 ngày |
| 5 | `days_61_90` | 61 đến 90 ngày |
| 6 | `days_over_90` | trên 90 ngày |
| 7 | `over_90_pct` | tỷ trọng trên 90 ngày |

**Sắp xếp:** Theo `payer` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| payer | open_amount | days_0_30 | days_31_60 | days_61_90 | days_over_90 | over_90_pct |
|---|---|---|---|---|---|---|
| Patient | 79650 | 30900 | 24300 | 0 | 24450 | 30.7 |
| Private insurer | 89200 | 8200 | 34000 | 30200 | 16800 | 18.8 |
| Public fund | 109150 | 47400 | 9750 | 13050 | 38950 | 35.7 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
