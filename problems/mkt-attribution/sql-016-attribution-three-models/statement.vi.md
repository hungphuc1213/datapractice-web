# Ba mô hình attribution cạnh nhau

> Khóa: **Marketing & Growth Analytics** · Chủ đề: **Attribution và incrementality** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Quản lý kênh nào cũng dùng mô hình có lợi cho kênh của mình. Hãy đặt last click, first click và linear trong một bảng để mọi người nói về cùng một bộ số.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `customer_id` | INTEGER | khách hàng (mỗi khách một đơn) |
| `ordered_at` | TIMESTAMP | thời điểm đặt |
| `amount` | INTEGER | giá trị đơn (VND) |

**`touchpoints`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `touch_id` | INTEGER | lần tiếp xúc |
| `customer_id` | INTEGER | khách hàng |
| `channel` | TEXT | kênh |
| `touched_at` | TIMESTAMP | thời điểm tiếp xúc |

## Yêu cầu

- Một lần tiếp xúc được tính nếu diễn ra **trước hoặc đúng lúc** đặt đơn và cách đơn **dưới 7 ngày**.
- `last_click` và `first_click` ghi toàn bộ giá trị cho một lần tiếp xúc, `linear` chia đều cho mọi lần tiếp xúc của đơn (0 chữ số ở bước cuối). Ghi 0 khi kênh không được gì.
- Đơn không có lần tiếp xúc nào được tính thì thuộc kênh `Direct`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh hoặc Direct |
| 2 | `last_click` | doanh thu theo last click |
| 3 | `first_click` | doanh thu theo first click |
| 4 | `linear` | doanh thu theo linear |

**Sắp xếp:** Theo `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| channel | last_click | first_click | linear |
|---|---|---|---|
| Direct | 5244000 | 5244000 | 5244000 |
| E-mail | 300000 | 300000 | 300000 |
| Search | 1020000 | 2640000 | 1720000 |
| Social | 1116000 | 936000 | 870000 |
| Video | 4164000 | 2724000 | 3710000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
