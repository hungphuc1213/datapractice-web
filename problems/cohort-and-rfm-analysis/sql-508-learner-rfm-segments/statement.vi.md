# Tổng hợp phân khúc RFM của học viên

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Nhóm CRM gán điểm RFM của mỗi học viên trả tiền vào một **phân khúc** có tên và muốn một bản tóm tắt một trang: mỗi phân khúc có bao nhiêu học viên và bao nhiêu doanh thu - kể cả phân khúc đang trống, để dashboard luôn hiện đủ 7 phân khúc.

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
- Gán mỗi học viên vào **đúng một** phân khúc theo các quy tắc dưới đây, xét **từ trên xuống**; quy tắc khớp đầu tiên được chọn (`r`, `f`, `m` = `r_score`, `f_score`, `m_score`):

  | Ưu tiên | Phân khúc | Quy tắc |
  |---|---|---|
  | 1 | `Champions` | `r >= 4 AND f >= 4 AND m >= 4` |
  | 2 | `Loyal Learners` | `f >= 4` |
  | 3 | `Potential Loyalist` | `r >= 4 AND f BETWEEN 2 AND 3` |
  | 4 | `New Learners` | `r >= 4 AND f = 1` |
  | 5 | `At Risk` | `r <= 2 AND f >= 3` |
  | 6 | `Lost` | `r <= 2 AND f <= 2` |
  | 7 | `Need Attention` | mọi học viên còn lại |

- Với mỗi trong **7 phân khúc**, xuất `learner_count` (số học viên) và `total_monetary` (tổng `monetary` của họ). Phân khúc không có học viên nào vẫn phải xuất hiện với `0` và `0` (không phải NULL).
- Tên phân khúc phải viết đúng như trong bảng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `segment` | Tên phân khúc |
| 2 | `learner_count` | Số học viên trong phân khúc |
| 3 | `total_monetary` | Tổng `monetary` của các học viên đó, 0 nếu không có |

**Sắp xếp:** `learner_count` giảm dần, rồi `segment` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| segment | learner_count | total_monetary |
|---|---|---|
| Loyal Learners | 4 | 473.90 |
| Potential Loyalist | 2 | 115.97 |
| At Risk | 1 | 25.98 |
| Lost | 1 | 9.99 |
| Need Attention | 1 | 20.98 |
| New Learners | 1 | 12.99 |
| Champions | 0 | 0 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
