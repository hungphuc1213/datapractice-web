-- Expected verdict: WA
-- Bug: Cohort is based on every ride (cancelled included) -> riders land in the wrong cohort
-- Bug (vi): Cohort dựa trên mọi chuyến (kể cả bị hủy) → khách rơi vào sai cohort
WITH first_any AS (
    SELECT rider_id, CAST(DATE_TRUNC('month', MIN(ride_date)) AS DATE) AS cohort_start
    FROM rides WHERE rider_id IS NOT NULL GROUP BY rider_id
),
valid_rides AS (
    SELECT rider_id, CAST(DATE_TRUNC('month', ride_date) AS DATE) AS ride_month
    FROM rides WHERE ride_status = 'completed' AND rider_id IS NOT NULL
),
activity AS (
    SELECT DISTINCT v.rider_id, f.cohort_start,
           CAST(
               (EXTRACT(YEAR FROM v.ride_month) - EXTRACT(YEAR FROM f.cohort_start)) * 12
             + (EXTRACT(MONTH FROM v.ride_month) - EXTRACT(MONTH FROM f.cohort_start))
           AS INTEGER) AS month_number
    FROM valid_rides v INNER JOIN first_any f ON v.rider_id = f.rider_id
),
cohort_size AS (
    SELECT cohort_start, COUNT(DISTINCT rider_id) AS cohort_size FROM activity GROUP BY cohort_start
)
SELECT TO_CHAR(a.cohort_start, 'YYYY-MM') AS cohort_month, a.month_number, s.cohort_size,
       COUNT(DISTINCT a.rider_id) AS active_riders,
       ROUND(COUNT(DISTINCT a.rider_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a INNER JOIN cohort_size s ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
