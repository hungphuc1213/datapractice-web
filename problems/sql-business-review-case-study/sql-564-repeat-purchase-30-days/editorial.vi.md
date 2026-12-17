## Hướng giải

1. Gắn mỗi đơn delivered với ngày đầu tiên của khách bằng MIN dạng window.
2. Theo khách, `BOOL_OR(chênh lệch ngày BETWEEN 1 AND 30)` đúng nếu có ít nhất một đơn mua lại trong khoảng.
3. JOIN thành phố và đếm bằng FILTER.

## Query tham khảo

```sql
WITH d AS (
    SELECT customer_id, order_date,
           MIN(order_date) OVER (PARTITION BY customer_id) AS first_date
    FROM orders
    WHERE status = 'delivered'
), per_customer AS (
    SELECT customer_id,
           BOOL_OR(order_date - first_date BETWEEN 1 AND 30) AS repeated
    FROM d
    GROUP BY customer_id
)
SELECT c.city,
       COUNT(*)                                              AS first_buyers,
       COUNT(*) FILTER (WHERE p.repeated)                    AS repeaters,
       ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
FROM per_customer p
JOIN customers c ON c.customer_id = p.customer_id
GROUP BY c.city
ORDER BY c.city;
```

## Lỗi thường gặp

- đơn thứ hai trong ngày đầu tiên được tính là mua lại
- tính mọi đơn sau đó, không chỉ trong 30 ngày
- đơn bị hủy cũng được tính là lần mua lại

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
