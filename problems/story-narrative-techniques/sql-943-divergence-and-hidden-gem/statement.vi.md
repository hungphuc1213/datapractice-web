# Tìm divergence và hidden gem

> Khóa: **Data Storytelling** · Chủ đề: **Mạch kể & kỹ thuật** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Lotus Mart, một chuỗi cửa hàng tiện lợi giả lập ở 8 thành phố. Bạn đang chuẩn bị buổi review kinh doanh tháng và cần hai thứ làm câu chuyện hấp dẫn: một điểm phân kỳ (divergence) và một viên ngọc ẩn (hidden gem).

## Dữ liệu

**`city_monthly`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | DATE | ngày đầu tháng (hai tháng) |
| `city` | TEXT | thành phố |
| `revenue` | BIGINT | doanh thu (VND) |
| `new_customers` | INTEGER | thành viên mới lần đầu |

## Yêu cầu

- So sánh tháng sau với tháng trước theo thành phố: `revenue_growth` và `customer_growth` tính bằng % (2 chữ số).
- `revenue_share` = doanh thu thành phố ở tháng sau / tổng doanh thu tháng sau × 100 (2 chữ số).
- `label` = 'divergence' khi hai mức tăng trưởng trái dấu (một > 0, một < 0);
- ngược lại 'hidden gem' khi revenue_share < 10 và revenue_growth > 2 × tăng trưởng doanh thu của cả chuỗi; còn lại 'normal'.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố |
| 2 | `revenue_share` | % doanh thu tháng sau |
| 3 | `revenue_growth` | % tăng trưởng doanh thu |
| 4 | `customer_growth` | % tăng trưởng khách mới |
| 5 | `label` | 'divergence', 'hidden gem' hoặc 'normal' |

**Sắp xếp:** Theo `label` A→Z, rồi `revenue_share` giảm dần.

## Kết quả mẫu trên dữ liệu ví dụ (8/8 dòng)

| city | revenue_share | revenue_growth | customer_growth | label |
|---|---|---|---|---|
| Hue | 3.43 | 2.63 | -2.64 | divergence |
| Da Nang | 2.76 | 8.35 | -12.33 | divergence |
| Vung Tau | 6.4 | 42.75 | 35.84 | hidden gem |
| Nha Trang | 4.22 | 9.09 | 5.56 | hidden gem |
| Ha Noi | 38.13 | 5.08 | 5.88 | normal |
| Ho Chi Minh | 31.54 | -4.52 | -2.53 | normal |
| Can Tho | 7.2 | 6.49 | 6.86 | normal |
| Hai Phong | 6.33 | -1.37 | -3.04 | normal |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
