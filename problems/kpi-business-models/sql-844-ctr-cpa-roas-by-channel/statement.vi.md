# CTR, CPA và ROAS theo kênh

> Khóa: **KPI Metrics** · Chủ đề: **KPI theo mô hình kinh doanh** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại AdSpark, một agency performance marketing giả lập. Khách hàng muốn biết kênh nào mang lại conversion rẻ nhất và lợi nhuận trên chi phí quảng cáo tốt nhất.

## Dữ liệu

**`ad_daily`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | DATE | ngày |
| `channel` | TEXT | kênh quảng cáo |
| `impressions` | INTEGER | lượt hiển thị |
| `clicks` | INTEGER | lượt click |
| `spend` | INTEGER | chi phí quảng cáo (VND) |
| `conversions` | INTEGER | số đơn được ghi nhận |
| `revenue` | INTEGER | doanh thu từ các đơn đó (VND) |

## Yêu cầu

- Mỗi kênh một dòng trên toàn bộ giai đoạn.
- `ctr` = clicks / impressions × 100, 2 chữ số, tính trên **tổng** (không lấy trung bình CTR từng ngày).
- `cpa` = spend / conversions, 0 chữ số; NULL nếu kênh không có conversion.
- `roas` = revenue / spend, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `spend` | tổng chi phí |
| 3 | `ctr` | tỷ lệ click (%) |
| 4 | `cpa` | chi phí mỗi conversion |
| 5 | `roas` | doanh thu trên mỗi đồng chi phí |

**Sắp xếp:** Theo `roas` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| channel | spend | ctr | cpa | roas |
|---|---|---|---|---|
| TikTok | 10300000 | 1.37 | 28771 | 16.22 |
| Facebook | 10500000 | 2.08 | 58333 | 6.91 |
| Google | 15900000 | 1.53 | 95210 | 4.73 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
