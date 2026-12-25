-- Expected verdict: WA
-- Bug: lets short stays cancel out the long ones
-- Bug (vi): để ca nằm ngắn bù trừ cho ca nằm dài
WITH s AS (
    SELECT s.procedure, b.expected_days, GREATEST(s.discharged_on - s.admitted_on, 1) AS los
    FROM stays s JOIN benchmarks b ON b.procedure = s.procedure WHERE s.discharged_on IS NOT NULL
)
SELECT procedure, COUNT(*) AS stays, ROUND(AVG(los), 2) AS alos, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY los)::numeric, 1) AS median_los, expected_days,
       COUNT(*) FILTER (WHERE los > 2 * expected_days) AS long_stays, SUM(los - expected_days) AS excess_days
FROM s GROUP BY procedure, expected_days ORDER BY excess_days DESC, procedure;
