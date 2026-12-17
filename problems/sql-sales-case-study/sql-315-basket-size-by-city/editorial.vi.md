## Hướng giải

1. JOIN orders → customers (thành phố) và orders → order_items (dòng hàng).
2. Số đơn vị mỗi đơn = SUM(quantity) / COUNT(DISTINCT order_id); số dòng mỗi đơn = COUNT(*) / COUNT(DISTINCT order_id).
3. Ép về numeric trước khi chia.

## Query tham khảo

```sql
SELECT
    c.city,
    COUNT(DISTINCT o.order_id)                                       AS orders,
    ROUND(SUM(oi.quantity)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_units,
    ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2)         AS avg_lines
FROM orders o
JOIN customers c    ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY c.city
ORDER BY c.city;
```

## Lỗi thường gặp

- AVG(quantity) là số đơn vị mỗi dòng, không phải mỗi đơn
- chia số nguyên làm mất phần thập phân
- giữ cả đơn bị hủy

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
