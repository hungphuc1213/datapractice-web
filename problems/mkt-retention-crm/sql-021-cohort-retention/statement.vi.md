# Cohort retention từ đơn hàng thô

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Giữ chân khách hàng và CRM** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Voucher tháng 3 mang về nhiều khách mới. Họ có quay lại không? Hãy dựng bảng retention từ đơn hàng tháng 1 đến tháng 4.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `customer_id` | INTEGER | khách hàng |
| `order_date` | DATE | ngày đặt, tháng 1 đến tháng 4/2026 |

## Yêu cầu

- `cohort` = tháng của đơn **đầu tiên** của khách, dạng `YYYY-MM`.
- `month_no` = số tháng lịch sau tháng cohort (0 = cùng tháng).
- `customers` đếm mỗi khách một lần mỗi tháng. `retention_pct` = số khách / số khách của cohort ở tháng 0 × 100, 1 chữ số.
- Tháng không có khách quay lại thì không có dòng.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cohort` | tháng của đơn đầu |
| 2 | `month_no` | số tháng sau đó |
| 3 | `customers` | số khách hoạt động |
| 4 | `retention_pct` | tỷ lệ so với cohort |

**Sắp xếp:** Theo `cohort`, rồi `month_no`.

## Kết quả mẫu trên dữ liệu ví dụ (9/9 dòng)

| cohort | month_no | customers | retention_pct |
|---|---|---|---|
| 2026-01 | 0 | 13 | 100 |
| 2026-01 | 1 | 7 | 53.8 |
| 2026-01 | 2 | 10 | 76.9 |
| 2026-01 | 3 | 5 | 38.5 |
| 2026-02 | 0 | 13 | 100 |
| 2026-02 | 1 | 6 | 46.2 |
| 2026-02 | 2 | 8 | 61.5 |
| 2026-03 | 0 | 25 | 100 |
| 2026-03 | 1 | 4 | 16 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
