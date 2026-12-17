## Hướng giải

1. Sau khi JOIN, mỗi **dòng hàng** là một dòng (fan-out).
2. Đếm đơn bằng `COUNT(DISTINCT order_id)`.
3. AOV = tổng doanh thu / số đơn không trùng; `AVG` theo dòng sẽ trả lời câu hỏi khác.

## Query tham khảo

```sql
SELECT
    DATE_TRUNC('month', o.order_date)::date                         AS month_start,
    o.channel,
    COUNT(DISTINCT o.order_id)                                      AS orders,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0)                             AS revenue,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) / COUNT(DISTINCT o.order_id), 0) AS aov
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
WHERE o.status = 'completed'
GROUP BY 1, 2
ORDER BY month_start, o.channel;
```

## Lỗi thường gặp

- AVG trên các dòng đã JOIN là trung bình dòng hàng, không phải đơn
- COUNT(o.order_id) đếm dòng hàng sau khi JOIN
- quên tách theo kênh

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
