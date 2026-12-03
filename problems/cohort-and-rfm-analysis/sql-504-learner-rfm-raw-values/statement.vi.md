# Giá trị RFM thô của học viên trả tiền

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Nhóm CRM bắt đầu phân tích RFM. Bước 1 là tính các giá trị thô **Recency, Frequency và Monetary** của mỗi học viên trả tiền, đo từ một ngày snapshot cố định.

## Dữ liệu

**`purchases`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `purchase_id` | INTEGER | Mã giao dịch (khóa chính, duy nhất) |
| `learner_id` | INTEGER | Học viên mua gói; NULL với lượt đổi mã quà tặng không gắn với tài khoản học viên |
| `plan` | TEXT | `'Monthly'` / `'Annual'` / `'Lifetime'` / `'Booster Pack'` |
| `purchased_at` | DATE | Ngày mua |
| `amount` | NUMERIC(10,2) | Số tiền thu (USD); `0.00` với mã khuyến mãi miễn phí, số âm với chargeback |
| `payment_status` | TEXT | `'paid'` / `'refunded'` / `'failed'` |

## Yêu cầu

- **Làm sạch** - một **giao dịch hợp lệ** có `payment_status = 'paid'`, `learner_id` khác NULL và `amount > 0`. Bỏ qua mọi dòng khác ở mọi bước của bài này, kể cả khi tính ngày snapshot: ngày này chỉ dựa trên giao dịch hợp lệ.
- `snapshot_date` = **ngày giao dịch hợp lệ muộn nhất + 1 ngày** (không dùng `CURRENT_DATE`).
- `recency_days` = `snapshot_date` trừ ngày giao dịch hợp lệ gần nhất của học viên (tính bằng ngày, nên luôn >= 1).
- `frequency` = số giao dịch hợp lệ khác nhau (`purchase_id`) của học viên. Hai giao dịch trong cùng ngày tính là 2.
- `monetary` = tổng `amount` các giao dịch hợp lệ của học viên.
- Mỗi học viên có ít nhất một giao dịch hợp lệ là một dòng.
- Kiến thức PostgreSQL hữu ích: `date + 1` cộng một ngày vào DATE; `date_a - date_b` trả về số ngày kiểu INTEGER.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `recency_days` | Số ngày kiểu INTEGER (càng nhỏ càng tốt) |
| 3 | `frequency` | Số giao dịch hợp lệ |
| 4 | `monetary` | Tổng số tiền hợp lệ (USD) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| learner_id | recency_days | frequency | monetary |
|---|---|---|---|
| 1001 | 1 | 4 | 51.96 |
| 1002 | 81 | 3 | 72.97 |
| 1003 | 78 | 2 | 25.98 |
| 1004 | 18 | 2 | 94.98 |
| 1005 | 83 | 1 | 9.99 |
| 1006 | 50 | 2 | 253.99 |
| 1007 | 7 | 2 | 25.98 |
| 1008 | 27 | 2 | 20.98 |
| 1009 | 11 | 1 | 12.99 |
| 1010 | 13 | 1 | 89.99 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
