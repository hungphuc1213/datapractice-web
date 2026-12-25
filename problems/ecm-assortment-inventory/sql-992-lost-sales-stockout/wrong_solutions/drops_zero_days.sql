-- Expected verdict: WA
-- Bug: leaves out days with stock but no sale
-- Bug (vi): bỏ những ngày còn hàng nhưng không bán được
WITH d AS (SELECT sku, COUNT(*) FILTER (WHERE in_stock = 0) AS days_out, AVG(units_sold) FILTER (WHERE units_sold > 0) AS avg_demand FROM daily_stock GROUP BY sku)
SELECT d.sku, d.days_out, ROUND(d.avg_demand, 2) AS avg_daily_demand, ROUND(d.avg_demand * d.days_out, 1) AS lost_units,
       ROUND(d.avg_demand * d.days_out * p.price, 0) AS lost_revenue
FROM d JOIN products p ON p.sku = d.sku WHERE d.days_out > 0 ORDER BY lost_revenue DESC NULLS LAST, d.sku;
