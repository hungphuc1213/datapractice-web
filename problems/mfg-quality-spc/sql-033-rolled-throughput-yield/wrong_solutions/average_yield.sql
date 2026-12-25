-- Expected verdict: WA
-- Bug: averages the three yields instead of multiplying them
-- Bug (vi): lấy trung bình ba yield thay vì nhân
WITH s AS (
    SELECT model, step, COUNT(*) FILTER (WHERE attempt = 1 AND result = 'pass') * 1.0 / COUNT(*) FILTER (WHERE attempt = 1) AS fpy
    FROM inspections GROUP BY model, step
), w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY model ORDER BY fpy, step) AS rn FROM s)
SELECT model, ROUND(AVG(fpy) * 100, 1) AS rty_pct, MAX(step) FILTER (WHERE rn = 1) AS weakest_step, ROUND(MIN(fpy) * 100, 1) AS weakest_fpy_pct
FROM w GROUP BY model ORDER BY model;
