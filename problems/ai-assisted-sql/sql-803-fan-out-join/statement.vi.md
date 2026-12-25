# Doanh thu tăng gấp đôi sau một đêm

> Khóa: **AI for Data Analyst** · Chủ đề: **Viết SQL cùng AI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Trợ lý AI tại Kite Commerce được yêu cầu tính giá trị đặt hàng và số tiền đã thanh toán theo kênh. Dashboard đang hiện doanh thu cao hơn hẳn hệ thống kế toán. Một đơn có thể có nhiều item **và** nhiều lần thanh toán.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính số đơn, giá trị đặt hàng và số tiền đã thanh toán theo từng kênh.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `channel` | TEXT | kênh bán |

**`order_items`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `item_id` | INTEGER | dòng hàng |
| `order_id` | INTEGER | đơn hàng |
| `quantity` | INTEGER | số lượng |
| `unit_price` | INTEGER | đơn giá (VND) |

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | INTEGER | lần thanh toán |
| `order_id` | INTEGER | đơn hàng |
| `amount` | INTEGER | số tiền (VND) |

## Yêu cầu

- Theo `channel`: `orders` = số đơn hàng.
- `ordered_value` = tổng `quantity × unit_price`, mỗi item chỉ tính một lần.
- `paid_amount` = tổng `amount`, mỗi lần thanh toán chỉ tính một lần.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh bán |
| 2 | `orders` | số đơn |
| 3 | `ordered_value` | giá trị các item |
| 4 | `paid_amount` | số tiền đã thanh toán |

**Sắp xếp:** Theo `ordered_value` giảm dần, rồi `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| channel | orders | ordered_value | paid_amount |
|---|---|---|---|
| App | 3 | 7800000 | 7800000 |
| Website | 6 | 6950000 | 6950000 |
| Marketplace | 5 | 3570000 | 3570000 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Lấy một đơn có 2 item và 3 lần thanh toán. Sau hai phép join, đơn này nằm trên mấy dòng, và `SUM` sẽ cộng ra sao?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Viết hai CTE, một cho `order_items`, một cho `payments`, mỗi cái `GROUP BY order_id`. Khi đó mỗi đơn chỉ còn một dòng và join vào `orders` sẽ an toàn.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
