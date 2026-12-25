-- Expected verdict: WA
-- Bug: counts same-day stays as 0 days
-- Bug (vi): tính ca ra viện trong ngày là 0 ngày
WITH s AS (
    SELECT s.procedure, b.expected_days, (s.discharged_on - s.admitted_on) AS los
    FROM stays s JOIN benchmarks b ON b.procedure = s.procedure WHERE s.discharged_on IS NOT NULL
)
SELECT procedure, COUNT(*) AS stays, ROUND(AVG(los), 2) AS alos, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY los)::numeric, 1) AS median_los, expected_days,
       COUNT(*) FILTER (WHERE los > 2 * expected_days) AS long_stays, SUM(GREATEST(los - expected_days, 0)) AS excess_days
FROM s GROUP BY procedure, expected_days ORDER BY excess_days DESC, procedure;
