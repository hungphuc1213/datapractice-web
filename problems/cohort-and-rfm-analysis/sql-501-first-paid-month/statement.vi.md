# Tháng trả tiền đầu tiên của mỗi học viên

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Trước khi làm báo cáo cohort, nhóm Growth cần **cohort khách hàng** của mỗi học viên: tháng của lần mua trả tiền thật đầu tiên.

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

- **Làm sạch** - một **giao dịch hợp lệ** có `payment_status = 'paid'`, `learner_id` khác NULL và `amount > 0`. Bỏ qua mọi dòng khác ở mọi bước của bài này.
- `first_paid_date` = ngày của **giao dịch hợp lệ đầu tiên** của học viên. Thanh toán thất bại, hoàn tiền hoặc mã khuyến mãi miễn phí dùng trước đó **không** được tính là lần mua đầu tiên.
- `cohort_month` = tháng của `first_paid_date`, định dạng `'YYYY-MM'` (ví dụ `'2025-11'`).
- Mỗi học viên có ít nhất một giao dịch hợp lệ là một dòng (học viên chỉ có dòng không hợp lệ thì không xuất hiện).
- Hàm PostgreSQL hữu ích: `TO_CHAR(d, 'YYYY-MM')`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `first_paid_date` | Ngày (DATE) của giao dịch hợp lệ đầu tiên |
| 3 | `cohort_month` | TEXT `'YYYY-MM'` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| learner_id | first_paid_date | cohort_month |
|---|---|---|
| 1001 | 2025-10-03 | 2025-10 |
| 1002 | 2025-10-11 | 2025-10 |
| 1003 | 2025-11-05 | 2025-11 |
| 1004 | 2025-11-22 | 2025-11 |
| 1005 | 2025-11-30 | 2025-11 |
| 1006 | 2025-12-12 | 2025-12 |
| 1007 | 2025-12-28 | 2025-12 |
| 1008 | 2026-01-07 | 2026-01 |
| 1009 | 2026-02-10 | 2026-02 |
| 1010 | 2026-02-08 | 2026-02 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
