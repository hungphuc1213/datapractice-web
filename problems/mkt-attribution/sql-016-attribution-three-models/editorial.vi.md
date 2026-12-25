## Hướng giải

1. Đặt cả hai điều kiện thời gian vào `ON` của `LEFT JOIN`.
2. Đánh số lần tiếp xúc từ đầu và từ cuối, đồng thời đếm số lần.
3. Kiểm tra: mỗi cột trong ba cột đều cộng lại bằng tổng của `orders` (sai lệch do làm tròn).

## Query tham khảo

```sql
WITH t AS (
    SELECT o.order_id, o.amount, COALESCE(p.channel, 'Direct') AS channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at DESC, p.touch_id DESC) AS from_last,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at, p.touch_id) AS from_first,
           COUNT(*) OVER (PARTITION BY o.order_id) AS n
    FROM orders o LEFT JOIN touchpoints p ON p.customer_id = o.customer_id AND p.touched_at <= o.ordered_at AND p.touched_at > o.ordered_at - INTERVAL '7 days'
)
SELECT channel, COALESCE(SUM(amount) FILTER (WHERE from_last = 1), 0) AS last_click, COALESCE(SUM(amount) FILTER (WHERE from_first = 1), 0) AS first_click,
       ROUND(SUM(amount * 1.0 / n), 0) AS linear
FROM t GROUP BY channel ORDER BY channel;
```

## Lỗi thường gặp

- tính cả lần tiếp xúc sau khi mua, vốn không thể tạo ra đơn
- inner join làm mất đơn không có tiếp xúc nên tổng bị thiếu
- ghi đủ giá trị cho mọi lần tiếp xúc: cùng một đơn bị tính nhiều lần

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
