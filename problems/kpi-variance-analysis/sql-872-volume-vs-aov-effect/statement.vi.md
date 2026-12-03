# Biến động doanh thu: do số đơn hay do AOV

> Khóa: **KPI Metrics** · Chủ đề: **Phân tích biến động KPI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bếp Nhà, một chuỗi siêu thị thực phẩm giả lập có cửa hàng ở nhiều vùng. Ban giám đốc muốn hiểu vì sao số liệu tháng này biến động.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn |
| `order_date` | DATE | ngày |
| `amount` | INTEGER | giá trị đơn (VND) |
| `status` | TEXT | 'completed' hoặc 'cancelled' |

## Yêu cầu

- Chỉ đơn hoàn thành, theo tháng: số đơn, doanh thu, AOV = doanh thu / số đơn.
- Với mọi tháng trừ tháng đầu: `revenue_change` = doanh thu - doanh thu tháng trước;
- `volume_effect` = (số đơn - số đơn tháng trước) × AOV tháng trước; `aov_effect` = (AOV - AOV tháng trước) × số đơn.
- Hai hiệu ứng cộng lại bằng mức thay đổi. Làm tròn các hiệu ứng 0 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | ngày đầu tháng |
| 2 | `orders` | số đơn hoàn thành |
| 3 | `revenue` | doanh thu |
| 4 | `revenue_change` | thay đổi so với tháng trước |
| 5 | `volume_effect` | phần do số đơn |
| 6 | `aov_effect` | phần do giá trị đơn |

**Sắp xếp:** Theo `month` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| month | orders | revenue | revenue_change | volume_effect | aov_effect |
|---|---|---|---|---|---|
| 2026-05-01 | 20 | 9020000 | 3140000 | 2520000 | 620000 |
| 2026-06-01 | 24 | 8490000 | -530000 | 1804000 | -2334000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
