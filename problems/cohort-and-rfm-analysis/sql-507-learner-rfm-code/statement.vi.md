# Mã RFM của học viên với điểm NTILE ổn định

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Nhóm CRM chuyển giá trị RFM thô thành điểm 1-5 và một **mã RFM** 3 ký tự như `'545'`, rồi gửi danh sách (mã tốt nhất trước) sang công cụ gửi thông báo đẩy.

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
- Chấm điểm mỗi học viên từ 1 đến 5 bằng `NTILE(5)` (5 là tốt nhất). Dùng đúng các thứ tự window dưới đây (các cột cuối dùng để phân định khi bằng nhau, giúp kết quả ổn định):
  - `r_score = NTILE(5) OVER (ORDER BY recency_days DESC, learner_id ASC)` (học viên gần đây nhất được 5)
  - `f_score = NTILE(5) OVER (ORDER BY frequency ASC, monetary ASC, learner_id ASC)`
  - `m_score = NTILE(5) OVER (ORDER BY monetary ASC, learner_id ASC)`
- `rfm_code` = `r_score`, `f_score` và `m_score` ghép lại thành TEXT, ví dụ `'545'`.
- Mỗi học viên có ít nhất một giao dịch hợp lệ là một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `r_score` | 1-5 |
| 3 | `f_score` | 1-5 |
| 4 | `m_score` | 1-5 |
| 5 | `rfm_code` | TEXT, ví dụ `'545'` |

**Sắp xếp:** `rfm_code` giảm dần, rồi `learner_id` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| learner_id | r_score | f_score | m_score | rfm_code |
|---|---|---|---|---|
| 1001 | 5 | 5 | 3 | 553 |
| 1007 | 5 | 3 | 3 | 533 |
| 1010 | 4 | 2 | 4 | 424 |
| 1009 | 4 | 1 | 1 | 411 |
| 1004 | 3 | 4 | 5 | 345 |
| 1008 | 3 | 2 | 2 | 322 |
| 1006 | 2 | 4 | 5 | 245 |
| 1003 | 2 | 3 | 2 | 232 |
| 1002 | 1 | 5 | 4 | 154 |
| 1005 | 1 | 1 | 1 | 111 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
