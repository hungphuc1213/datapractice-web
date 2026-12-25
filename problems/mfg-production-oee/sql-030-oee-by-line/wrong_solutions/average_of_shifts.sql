-- Expected verdict: WA
-- Bug: averages the OEE of the shifts: a short shift counts as much as a long one
-- Bug (vi): lấy trung bình OEE các ca: ca ngắn nặng ngang ca dài
SELECT line, ROUND(SUM(run_min) * 100.0 / SUM(planned_min), 1) AS availability_pct, ROUND(SUM(total_units * ideal_cycle_min) * 100.0 / SUM(run_min), 1) AS performance_pct,
       ROUND(SUM(good_units) * 100.0 / SUM(total_units), 1) AS quality_pct, ROUND(AVG(good_units * ideal_cycle_min * 100.0 / planned_min), 1) AS oee_pct
FROM shifts GROUP BY line ORDER BY line;
