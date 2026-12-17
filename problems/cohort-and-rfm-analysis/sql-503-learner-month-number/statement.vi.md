# Số tháng kể từ lần trả tiền đầu (cohort index)

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `purchases` ghi mọi lần mua gói: thuê bao Monthly và Annual, gói trọn đời Lifetime và gói lẻ Booster Pack. Bảng còn có các thanh toán thất bại và hoàn tiền, lượt đổi mã quà tặng không gắn với học viên, mã khuyến mãi miễn phí ghi số tiền `0.00` và các khoản chargeback ghi số âm. Để dựng bảng cohort, mỗi tháng học viên có trả tiền phải được biểu diễn bằng **số thứ tự tháng** so với tháng cohort của học viên (tháng 0, tháng 1, ...).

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
- `cohort_month` = tháng của **giao dịch hợp lệ đầu tiên** của học viên.
- Một **tháng hoạt động** của học viên là tháng lịch mà học viên có ít nhất một giao dịch hợp lệ. Xuất **một dòng cho mỗi cặp (học viên, tháng hoạt động)**, kể cả khi học viên mua nhiều lần trong tháng đó.
- `month_number` = số **tháng lịch** từ `cohort_month` đến `activity_month`: `(năm hoạt động - năm cohort) * 12 + (tháng hoạt động - tháng cohort)`. Chính tháng cohort là `0`. Ví dụ: 2025-12 -> 2026-01 là `1`; 2026-01-31 -> 2026-02-01 là `1` (tháng lịch, không phải số ngày / 30).
- `month_number` phải là INTEGER.
- Các hàm PostgreSQL hữu ích: `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `EXTRACT(MONTH FROM d)`, `TO_CHAR(d, 'YYYY-MM')`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `learner_id` | Mã học viên |
| 2 | `cohort_month` | TEXT `'YYYY-MM'` |
| 3 | `activity_month` | TEXT `'YYYY-MM'` |
| 4 | `month_number` | INTEGER, 0, 1, 2, ... |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (18/18 dòng)

| learner_id | cohort_month | activity_month | month_number |
|---|---|---|---|
| 1001 | 2025-10 | 2025-10 | 0 |
| 1001 | 2025-10 | 2025-11 | 1 |
| 1001 | 2025-10 | 2026-01 | 3 |
| 1001 | 2025-10 | 2026-02 | 4 |
| 1002 | 2025-10 | 2025-10 | 0 |
| 1002 | 2025-10 | 2025-12 | 2 |
| 1003 | 2025-11 | 2025-11 | 0 |
| 1003 | 2025-11 | 2025-12 | 1 |
| 1004 | 2025-11 | 2025-11 | 0 |
| 1004 | 2025-11 | 2026-02 | 3 |
| 1005 | 2025-11 | 2025-11 | 0 |
| 1006 | 2025-12 | 2025-12 | 0 |
| 1006 | 2025-12 | 2026-01 | 1 |
| 1007 | 2025-12 | 2025-12 | 0 |
| 1007 | 2025-12 | 2026-02 | 2 |
| 1008 | 2026-01 | 2026-01 | 0 |
| 1009 | 2026-02 | 2026-02 | 0 |
| 1010 | 2026-02 | 2026-02 | 0 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
