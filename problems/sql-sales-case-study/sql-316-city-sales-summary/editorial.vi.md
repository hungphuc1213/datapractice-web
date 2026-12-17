## Hướng giải

1. Tổng hợp doanh thu theo khách trước (CTE): mỗi người mua một dòng, nên JOIN sau không bị fan-out.
2. LEFT JOIN customers với CTE: `COUNT(*)` = số khách, `COUNT(s.customer_id)` = số người mua.
3. COALESCE doanh thu của thành phố không có người mua về 0.

## Query tham khảo

```sql
WITH sales AS (
    SELECT o.customer_id, SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p     ON p.product_id = oi.product_id
    WHERE o.status = 'completed'
    GROUP BY o.customer_id
)
SELECT
    c.city,
    COUNT(*)                                          AS customers,
    COUNT(s.customer_id)                              AS buyers,
    ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
    ROUND(COALESCE(SUM(s.revenue), 0), 0)             AS revenue
FROM customers c
LEFT JOIN sales s ON s.customer_id = c.customer_id
GROUP BY c.city
ORDER BY revenue DESC, c.city;
```

## Lỗi thường gặp

- INNER JOIN làm mất thành phố không có người mua
- JOIN dòng hàng trước nên `customers` đếm dòng hàng
- để revenue là NULL với thành phố không có người mua

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
