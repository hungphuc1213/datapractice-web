# Drill-down tìm chiều gây sụt giảm

> Khóa: **KPI Metrics** · Chủ đề: **Phân tích biến động KPI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bếp Nhà, một chuỗi siêu thị thực phẩm giả lập có cửa hàng ở nhiều vùng. Ban giám đốc muốn hiểu vì sao số liệu tháng này biến động.

## Dữ liệu

**`weekly_sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week` | DATE | thứ Hai của tuần (hai tuần) |
| `region` | TEXT | vùng |
| `channel` | TEXT | kênh bán |
| `category` | TEXT | ngành hàng |
| `revenue` | BIGINT | doanh thu (VND) |

## Yêu cầu

- So sánh tuần sau với tuần trước cho **mọi giá trị của mọi chiều** (region, channel, category).
- `change` = doanh thu tuần sau - tuần trước; `change_pct` = change / tuần trước × 100 (2 chữ số).
- Trả về 3 dòng có `change` âm nhất (tính bằng đồng, không phải %).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `dimension` | 'region', 'channel' hoặc 'category' |
| 2 | `value` | giá trị của chiều |
| 3 | `prev_week` | doanh thu tuần trước |
| 4 | `curr_week` | doanh thu tuần sau |
| 5 | `change` | chênh lệch |
| 6 | `change_pct` | % thay đổi |

**Sắp xếp:** Theo `change` tăng dần (âm nhất trước), rồi `dimension`, `value` A→Z; 3 dòng.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| dimension | value | prev_week | curr_week | change | change_pct |
|---|---|---|---|---|---|
| region | South | 756000000 | 378516046 | -377483954 | -49.93 |
| channel | Store | 768000000 | 595079745 | -172920255 | -22.52 |
| category | Drinks | 562000000 | 449748561 | -112251439 | -19.97 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
