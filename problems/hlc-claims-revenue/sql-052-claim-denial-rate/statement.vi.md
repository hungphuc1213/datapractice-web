# Bên bảo hiểm nào hay từ chối thanh toán?

> Khóa: **Healthcare Analytics** · Chủ đề: **Thanh toán bảo hiểm và doanh thu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bệnh viện điều trị trước rồi mới gửi hồ sơ thanh toán cho bên bảo hiểm. Phòng tài chính cần tỷ lệ từ chối tính theo số hồ sơ và theo giá trị.

## Dữ liệu

**`claims`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `claim_id` | INTEGER | hồ sơ |
| `insurer` | TEXT | bên bảo hiểm |
| `amount` | INTEGER | số tiền đề nghị thanh toán (nghìn VND) |
| `status` | TEXT | 'paid', 'denied' hoặc 'pending' |
| `denial_reason` | TEXT | lý do, NULL nếu không bị từ chối |

## Yêu cầu

- Hồ sơ đã có kết quả là hồ sơ được trả hoặc bị từ chối. Hồ sơ đang chờ không nằm trong các tỷ lệ.
- `denial_pct` = số hồ sơ bị từ chối / số hồ sơ đã có kết quả × 100. `denied_value_pct` = số tiền bị từ chối / số tiền đã có kết quả × 100. Cả hai lấy 1 chữ số.
- `pending_amount` = số tiền còn chờ kết quả.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `insurer` | bên bảo hiểm |
| 2 | `decided` | số hồ sơ đã có kết quả |
| 3 | `denied` | số hồ sơ bị từ chối |
| 4 | `denial_pct` | tỷ lệ từ chối theo số hồ sơ |
| 5 | `denied_value_pct` | tỷ lệ từ chối theo giá trị |
| 6 | `pending_amount` | số tiền chưa có kết quả |

**Sắp xếp:** Theo `insurer` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| insurer | decided | denied | denial_pct | denied_value_pct | pending_amount |
|---|---|---|---|---|---|
| Alpha Care | 21 | 5 | 23.8 | 17.7 | 60600 |
| Beta Life | 15 | 6 | 40 | 29.3 | 20900 |
| Public fund | 37 | 7 | 18.9 | 23.8 | 67100 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
