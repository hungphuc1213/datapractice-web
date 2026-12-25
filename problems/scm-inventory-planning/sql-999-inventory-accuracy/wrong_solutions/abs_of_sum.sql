-- Expected verdict: WA
-- Bug: takes the absolute value after the sum, so errors cancel out first
-- Bug (vi): lấy trị tuyệt đối sau khi cộng nên sai lệch đã triệt tiêu trước
SELECT zone, COUNT(*) AS locations, ROUND(COUNT(*) FILTER (WHERE counted_units = system_units) * 100.0 / COUNT(*), 2) AS accuracy_pct,
       SUM((counted_units - system_units) * unit_cost) AS net_variance, SUM(counted_units - system_units) * 0 + ABS(SUM((counted_units - system_units) * unit_cost)) AS gross_variance
FROM stock_count GROUP BY zone ORDER BY gross_variance DESC, zone;
