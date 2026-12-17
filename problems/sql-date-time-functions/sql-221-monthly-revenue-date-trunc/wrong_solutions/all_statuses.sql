-- Expected verdict: WA
-- Bug: counts cancelled orders too
-- Bug (vi): tính cả đơn bị hủy
SELECT DATE_TRUNC('month', ordered_at)::date AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders GROUP BY 1 ORDER BY 1;
