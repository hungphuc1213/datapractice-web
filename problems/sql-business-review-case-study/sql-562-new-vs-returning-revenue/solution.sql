WITH d AS (
    SELECT customer_id, amount,
           DATE_TRUNC('month', order_date)::date AS month_start,
           MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
    FROM orders
    WHERE status = 'delivered'
)
SELECT
    month_start,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
    COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0)   AS new_revenue,
    COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0)   AS returning_revenue
FROM d
GROUP BY month_start
ORDER BY month_start;
