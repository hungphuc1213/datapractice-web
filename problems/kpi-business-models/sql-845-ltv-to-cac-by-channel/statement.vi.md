# LTV / CAC theo kênh

> Khóa: **KPI Metrics** · Chủ đề: **KPI theo mô hình kinh doanh** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại AdSpark, một agency performance marketing giả lập. Khách hàng muốn biết kênh nào mang lại conversion rẻ nhất và lợi nhuận trên chi phí quảng cáo tốt nhất.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | khách hàng |
| `channel` | TEXT | kênh thu hút |
| `signup_date` | DATE | ngày đăng ký |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn |
| `customer_id` | INTEGER | khách hàng |
| `amount` | INTEGER | giá trị đơn (VND) |
| `status` | TEXT | 'paid' hoặc 'refunded' |

**`acquisition_spend`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | TEXT | kênh |
| `spend` | INTEGER | tổng chi phí thu hút (VND) |

## Yêu cầu

- `customers` = số khách kênh thu hút được; `cac` = spend / customers (0 chữ số).
- `ltv` = doanh thu paid của khách thuộc kênh / customers (0 chữ số): khách không có đơn paid nào vẫn được tính với giá trị 0.
- `ltv_cac` = ltv / cac (2 chữ số, tính từ giá trị chưa làm tròn); `decision` = 'invest' khi ltv_cac >= 3, ngược lại 'review'.
- Chỉ các kênh có ít nhất một khách.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `customers` | số khách thu hút |
| 3 | `cac` | chi phí thu hút mỗi khách |
| 4 | `ltv` | doanh thu paid mỗi khách |
| 5 | `ltv_cac` | LTV / CAC |
| 6 | `decision` | 'invest' hoặc 'review' |

**Sắp xếp:** Theo `ltv_cac` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| channel | customers | cac | ltv | ltv_cac | decision |
|---|---|---|---|---|---|
| Google | 6 | 183333 | 698333 | 3.81 | invest |
| Referral | 5 | 220000 | 758000 | 3.45 | invest |
| TikTok | 5 | 400000 | 1288000 | 3.22 | invest |
| Facebook | 5 | 440000 | 500000 | 1.14 | review |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
