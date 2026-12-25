SELECT department, COUNT(accepted_on) AS filled, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY accepted_on - opened_on)::numeric, 1) AS median_days_to_fill,
       COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
FROM positions GROUP BY department ORDER BY department;
