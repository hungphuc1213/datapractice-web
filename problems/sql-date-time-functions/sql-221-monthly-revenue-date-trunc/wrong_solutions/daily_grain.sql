-- Expected verdict: WA
-- Bug: groups by day instead of by month
-- Bug (vi): gom theo ngày thay vì theo tháng
SELECT ordered_at::date AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 1;
