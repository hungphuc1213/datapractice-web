# Đơn hàng theo khung giờ

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Mỗi đơn đặt tại quầy hoặc giao tận nơi là một dòng trong bảng `orders`; đơn bị hủy vẫn nằm trong bảng với status `'cancelled'`.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | mã đơn |
| `store` | TEXT | tên cửa hàng |
| `channel` | TEXT | 'in_store' hoặc 'delivery' |
| `ordered_at` | TIMESTAMP | ngày giờ đặt đơn |
| `delivered_at` | TIMESTAMP | thời điểm giao xong; NULL với đơn tại quầy và đơn bị hủy |
| `status` | TEXT | 'completed' hoặc 'cancelled' |
| `amount` | INTEGER | giá trị đơn (VND) |

## Yêu cầu

- Chỉ tính đơn **completed**.
- `day_part` theo giờ của `ordered_at`: giờ 6-10 → `'Morning'`, 11-13 → `'Lunch'`, 14-17 → `'Afternoon'`, 18-21 → `'Evening'`, giờ khác → `'Late'`. Ví dụ: 13:59:59 là giờ 13 → `'Lunch'`; 14:00:00 → `'Afternoon'`.
- `orders`: số đơn hoàn thành; `revenue`: tổng `amount`.
- Chỉ hiện các khung giờ có ít nhất một đơn hoàn thành.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `day_part` | Morning / Lunch / Afternoon / Evening / Late |
| 2 | `orders` | số đơn hoàn thành |
| 3 | `revenue` | tổng amount |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| day_part | orders | revenue |
|---|---|---|
| Afternoon | 5 | 430000 |
| Evening | 7 | 505000 |
| Late | 1 | 90000 |
| Lunch | 5 | 545000 |
| Morning | 4 | 175000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
