-- Expected verdict: WA
-- Bug: counts open positions as if they were filled on 30 June
-- Bug (vi): coi vị trí còn trống như đã lấp vào ngày 30/6
SELECT department, COUNT(accepted_on) AS filled, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY COALESCE(accepted_on, DATE '2026-06-30') - opened_on)::numeric, 1) AS median_days_to_fill,
       COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
FROM positions GROUP BY department ORDER BY department;
