SELECT zone, COUNT(*) AS locations, ROUND(COUNT(*) FILTER (WHERE counted_units = system_units) * 100.0 / COUNT(*), 2) AS accuracy_pct,
       SUM((counted_units - system_units) * unit_cost) AS net_variance, SUM(ABS(counted_units - system_units) * unit_cost) AS gross_variance
FROM stock_count GROUP BY zone ORDER BY gross_variance DESC, zone;
