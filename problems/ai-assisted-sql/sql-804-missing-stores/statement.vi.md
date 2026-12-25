# Ba cửa hàng biến mất khỏi báo cáo

> Khóa: **AI for Data Analyst** · Chủ đề: **Viết SQL cùng AI** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Giám đốc vận hành của Kite Commerce muốn báo cáo tháng có đủ mọi cửa hàng, **kể cả cửa hàng không có đơn hoàn tất**. Bản nháp có dùng LEFT JOIN nhưng vẫn thiếu vài cửa hàng.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Báo cáo số đơn hoàn tất và doanh thu theo cửa hàng. Nhớ dùng LEFT JOIN để không mất cửa hàng nào.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`stores`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store_id` | INTEGER | cửa hàng |
| `store_name` | TEXT | tên |
| `region` | TEXT | vùng |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `store_id` | INTEGER | cửa hàng |
| `amount` | INTEGER | giá trị đơn (VND) |
| `status` | TEXT | 'completed' hoặc 'cancelled' |

## Yêu cầu

- Mỗi cửa hàng trong `stores` là một dòng, không thiếu cửa hàng nào.
- `completed_orders` = số đơn hoàn tất, không có thì là 0.
- `revenue` = tổng `amount` của đơn hoàn tất, không có thì là 0 (không phải NULL).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store_name` | cửa hàng |
| 2 | `region` | vùng |
| 3 | `completed_orders` | số đơn hoàn tất |
| 4 | `revenue` | doanh thu hoàn tất |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `store_name` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (8/8 dòng)

| store_name | region | completed_orders | revenue |
|---|---|---|---|
| Store 06 | North | 3 | 2110000 |
| Store 01 | Central | 3 | 1440000 |
| Store 02 | South | 2 | 1330000 |
| Store 08 | Central | 2 | 1310000 |
| Store 07 | North | 2 | 1060000 |
| Store 03 | Central | 0 | 0 |
| Store 04 | South | 0 | 0 |
| Store 05 | Central | 0 | 0 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Đếm số dòng: bản nháp trả về ít cửa hàng hơn bảng `stores`. Với cửa hàng không có đơn, `o.status` mang giá trị gì, và `WHERE` xử lý dòng đó thế nào?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Chuyển điều kiện về `status` từ `WHERE` lên phần `ON` của `LEFT JOIN`. Phần còn lại của query giữ nguyên.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
