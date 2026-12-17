# Ma trận retention theo cohort của học viên trả tiền (tháng 0-3)

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Ban lãnh đạo muốn **bảng cohort** kinh điển: mỗi cohort khách hàng một dòng, mỗi số thứ tự tháng một cột, mỗi ô là tỉ lệ học viên của cohort quay lại trả tiền trong tháng đó.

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
- `cohort_month` = tháng (`'YYYY-MM'`) của giao dịch hợp lệ đầu tiên của học viên. `cohort_size` = số học viên trong cohort.
- Học viên **hoạt động ở tháng N** nếu có ít nhất một giao dịch hợp lệ trong tháng lịch cách tháng cohort N tháng (`month_number = (chênh lệch năm) * 12 + (chênh lệch tháng)`, nên 2025-12 -> 2026-01 là tháng 1).
- Tỉ lệ giữ chân của tháng N = `số học viên hoạt động ở tháng N / cohort_size * 100`, tức `ROUND(active_N * 100.0 / cohort_size, 2)`. Vì vậy tháng 0 luôn là `100.00`.
- Chỉ xuất các cột cho N = 0, 1, 2, 3 (hoạt động từ tháng 4 trở đi bị bỏ qua). Nếu không học viên nào của cohort hoạt động ở tháng N (kể cả các tháng sau khi dữ liệu kết thúc), giá trị là `0.00` - **không phải** NULL.
- Mỗi cohort một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort_month` | TEXT `'YYYY-MM'` |
| 2 | `cohort_size` | Số học viên trong cohort |
| 3 | `m0_pct` | % giữ chân ở tháng 0 (luôn là 100.00) |
| 4 | `m1_pct` | % giữ chân ở tháng 1, 2 chữ số thập phân |
| 5 | `m2_pct` | % giữ chân ở tháng 2, 2 chữ số thập phân |
| 6 | `m3_pct` | % giữ chân ở tháng 3, 2 chữ số thập phân |

**Sắp xếp:** `cohort_month` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| cohort_month | cohort_size | m0_pct | m1_pct | m2_pct | m3_pct |
|---|---|---|---|---|---|
| 2025-10 | 2 | 100.00 | 50.00 | 50.00 | 50.00 |
| 2025-11 | 3 | 100.00 | 33.33 | 0.00 | 33.33 |
| 2025-12 | 2 | 100.00 | 50.00 | 50.00 | 0.00 |
| 2026-01 | 1 | 100.00 | 0.00 | 0.00 | 0.00 |
| 2026-02 | 2 | 100.00 | 0.00 | 0.00 | 0.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
