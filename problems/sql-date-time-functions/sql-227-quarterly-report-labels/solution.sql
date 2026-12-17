SELECT
    TO_CHAR(ordered_at, 'YYYY-"Q"Q')         AS quarter_label,
    DATE_TRUNC('quarter', ordered_at)::date  AS first_day,
    COUNT(*)                                 AS orders,
    SUM(amount)                              AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1, 2
ORDER BY first_day;
