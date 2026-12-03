# Định lượng giá trị của đề xuất

> Khóa: **Data Storytelling** · Chủ đề: **Từ insight đến đề xuất** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Lotus Mart, một chuỗi cửa hàng tiện lợi giả lập. Insight của bạn: một số cửa hàng biến ít khách ghé thành người mua hơn hẳn các cửa hàng cùng khu vực. Trước khi đề xuất, COO hỏi: việc này đáng giá bao nhiêu?

## Dữ liệu

**`store_metrics`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store_id` | INTEGER | cửa hàng |
| `region` | TEXT | khu vực |
| `visitors` | INTEGER | lượt khách ghé tháng trước |
| `buyers` | INTEGER | số khách có mua |
| `avg_basket` | INTEGER | giá trị giỏ hàng trung bình (VND) |

## Yêu cầu

- `conversion` của cửa hàng = buyers / visitors. Mốc so sánh của khu vực là **trung vị** conversion các cửa hàng trong khu vực (PERCENTILE_CONT(0.5)).
- Với mỗi cửa hàng **dưới** trung vị khu vực: doanh thu tăng thêm = visitors × (trung vị − conversion) × avg_basket.
- Theo khu vực: `stores_below` và `extra_revenue` (tổng, làm tròn số nguyên). Khu vực không có cửa hàng nào dưới trung vị thì không xuất hiện.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | khu vực |
| 2 | `stores_below` | số cửa hàng dưới trung vị khu vực |
| 3 | `extra_revenue` | doanh thu tăng thêm nếu đạt trung vị (VND) |

**Sắp xếp:** Theo `extra_revenue` giảm dần, rồi `region` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| region | stores_below | extra_revenue |
|---|---|---|
| South | 3 | 317653250 |
| Central | 3 | 114717518 |
| North | 2 | 58825906 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
