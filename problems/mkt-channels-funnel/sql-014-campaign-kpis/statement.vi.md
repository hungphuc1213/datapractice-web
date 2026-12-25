# KPI chiến dịch trong một bảng

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Kênh marketing và phễu chuyển đổi** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Bốn chiến dịch chạy trong tháng 6. Team muốn mỗi chiến dịch một dòng với các chỉ số được bàn trong buổi họp tuần.

## Dữ liệu

**`ad_days`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | DATE | ngày |
| `campaign` | TEXT | chiến dịch |
| `impressions` | INTEGER | số lần hiển thị |
| `clicks` | INTEGER | số click |
| `spend` | INTEGER | chi phí quảng cáo (VND) |
| `orders` | INTEGER | số đơn |
| `revenue` | INTEGER | doanh thu (VND) |

## Yêu cầu

- `ctr_pct` = click / impressions × 100 và `cvr_pct` = đơn / click × 100, đều tính từ **tổng** của chiến dịch, 2 chữ số.
- `cpa` = chi phí / số đơn, 0 chữ số. NULL khi chiến dịch chưa có đơn.
- `roas` = doanh thu / chi phí, 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | chiến dịch |
| 2 | `spend` | tổng chi phí |
| 3 | `ctr_pct` | tỷ lệ click |
| 4 | `cvr_pct` | tỷ lệ chuyển đổi |
| 5 | `cpa` | chi phí mỗi đơn |
| 6 | `roas` | doanh thu trên mỗi đồng chi |

**Sắp xếp:** Theo `campaign` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| campaign | spend | ctr_pct | cvr_pct | cpa | roas |
|---|---|---|---|---|---|
| Banner | 7250000 | 0.28 | 0 | NULL | 0 |
| Influencer | 10850000 | 1.35 | 1.04 | 241111 | 1.78 |
| Search | 7500000 | 5.58 | 2.48 | 21368 | 20.07 |
| Video | 10750000 | 2.94 | 0.46 | 219388 | 2.11 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
