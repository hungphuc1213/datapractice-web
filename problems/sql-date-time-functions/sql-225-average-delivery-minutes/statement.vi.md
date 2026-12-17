# Thời gian giao hàng trung bình

> Khóa: **SQL Fundamentals** · Chủ đề: **Xử lý ngày giờ** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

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

- Chỉ tính đơn **giao hàng hoàn thành** (`channel = 'delivery'`, `delivered_at` khác NULL).
- Thời gian giao của một đơn = `delivered_at - ordered_at` tính bằng **phút**, gồm cả phần giờ và giây (1 giờ 05 phút 30 giây = 65.5 phút).
- Theo cửa hàng: `deliveries` (số đơn), `avg_minutes` (trung bình, làm tròn 1 chữ số), `max_minutes` (lâu nhất, làm tròn 1 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | tên cửa hàng |
| 2 | `deliveries` | số đơn giao xong |
| 3 | `avg_minutes` | số phút trung bình, 1 chữ số |
| 4 | `max_minutes` | lần giao lâu nhất (phút), 1 chữ số |

**Sắp xếp:** Theo `store` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (2/2 dòng)

| store | deliveries | avg_minutes | max_minutes |
|---|---|---|---|
| Brightwater Mall | 2 | 44.3 | 58.6 |
| Harbor Point | 3 | 77.1 | 100.5 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
