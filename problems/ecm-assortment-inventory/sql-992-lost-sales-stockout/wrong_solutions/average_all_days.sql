-- Expected verdict: WA
-- Bug: includes the empty days in the average, which hides the problem
-- Bug (vi): tính cả ngày hết hàng vào trung bình nên che mất vấn đề
WITH d AS (SELECT sku, COUNT(*) FILTER (WHERE in_stock = 0) AS days_out, AVG(units_sold) AS avg_demand FROM daily_stock GROUP BY sku)
SELECT d.sku, d.days_out, ROUND(d.avg_demand, 2) AS avg_daily_demand, ROUND(d.avg_demand * d.days_out, 1) AS lost_units,
       ROUND(d.avg_demand * d.days_out * p.price, 0) AS lost_revenue
FROM d JOIN products p ON p.sku = d.sku WHERE d.days_out > 0 ORDER BY lost_revenue DESC NULLS LAST, d.sku;
