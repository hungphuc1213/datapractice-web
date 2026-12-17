-- Expected verdict: WA
-- Bug: only the first order itself is 'new': a second order in the first month becomes returning
-- Bug (vi): chỉ đơn đầu tiên là 'mới': đơn thứ hai trong tháng đầu bị tính là quay lại
WITH d AS (SELECT customer_id, amount, DATE_TRUNC('month', order_date)::date AS month_start,
                  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn FROM orders WHERE status = 'delivered')
SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE rn = 1) AS new_customers,
       COUNT(DISTINCT customer_id) FILTER (WHERE rn > 1) AS returning_customers,
       COALESCE(SUM(amount) FILTER (WHERE rn = 1), 0) AS new_revenue, COALESCE(SUM(amount) FILTER (WHERE rn > 1), 0) AS returning_revenue
FROM d GROUP BY month_start ORDER BY month_start;
