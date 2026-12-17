# Doanh số theo thứ trong tuần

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
- `iso_weekday`: thứ trong tuần theo ISO của `ordered_at` (Thứ Hai = 1 … Chủ Nhật = 7), số nguyên.
- `weekday_name`: tên thứ bằng tiếng Anh, không có khoảng trắng thừa, ví dụ `Monday`, `Sunday` (`TO_CHAR(..., 'FMDay')`).
- `orders`: số đơn hoàn thành; `avg_amount`: `amount` trung bình, làm tròn 0 chữ số.
- Chỉ hiện các thứ có ít nhất một đơn hoàn thành.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `iso_weekday` | 1 = Thứ Hai … 7 = Chủ Nhật |
| 2 | `weekday_name` | tên thứ tiếng Anh |
| 3 | `orders` | số đơn hoàn thành |
| 4 | `avg_amount` | amount trung bình, 0 chữ số |

**Sắp xếp:** Theo `iso_weekday` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| iso_weekday | weekday_name | orders | avg_amount |
|---|---|---|---|
| 1 | Monday | 5 | 74000 |
| 2 | Tuesday | 4 | 66250 |
| 3 | Wednesday | 2 | 90000 |
| 4 | Thursday | 3 | 73333 |
| 5 | Friday | 4 | 87500 |
| 7 | Sunday | 1 | 35000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
