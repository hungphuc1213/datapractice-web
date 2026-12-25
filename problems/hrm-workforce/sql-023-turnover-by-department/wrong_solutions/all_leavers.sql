-- Expected verdict: WA
-- Bug: counts the departures of every year
-- Bug (vi): đếm người nghỉ của mọi năm
WITH d AS (
    SELECT department,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-01-01' AND (leave_date IS NULL OR leave_date > DATE '2025-01-01')) AS hc_start,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')) AS hc_end,
           COUNT(*) FILTER (WHERE leave_date IS NOT NULL) AS leavers,
           COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31' AND reason = 'resigned') AS voluntary
    FROM employees GROUP BY department
)
SELECT department, hc_start, hc_end, leavers, ROUND(leavers * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS turnover_pct,
       ROUND(voluntary * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS voluntary_pct
FROM d ORDER BY department;
