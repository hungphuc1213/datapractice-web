# Học viên trả tiền mới theo tháng cohort

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Nhóm Growth muốn biết **quy mô cohort** của từng cohort khách hàng: mỗi tháng có bao nhiêu học viên mới thực hiện lần mua trả tiền thật đầu tiên.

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
- `cohort_month` của học viên là tháng (`'YYYY-MM'`) của **giao dịch hợp lệ đầu tiên**.
- `new_learners` = số học viên có `cohort_month` là tháng đó. Mỗi học viên chỉ được tính **một lần**, ở đúng một cohort, dù sau đó mua bao nhiêu lần.
- Chỉ xuất các tháng có ít nhất một học viên mới.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort_month` | TEXT `'YYYY-MM'` |
| 2 | `new_learners` | Số học viên có được trong tháng đó |

**Sắp xếp:** `cohort_month` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| cohort_month | new_learners |
|---|---|
| 2025-10 | 2 |
| 2025-11 | 3 |
| 2025-12 | 2 |
| 2026-01 | 1 |
| 2026-02 | 2 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
