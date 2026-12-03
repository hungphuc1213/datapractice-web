-- Expected verdict: WA
-- Bug: month_number = days / 30 -> wrong at month boundaries (Jan 31 -> Feb 1 gives 0)
-- Bug (vi): Month_number = số ngày / 30 → sai ở ranh giới tháng (31/1 → 1/2 ra 0)
WITH valid_rides AS (
    SELECT rider_id, ride_date FROM rides WHERE ride_status = 'completed' AND rider_id IS NOT NULL
),
rider_cohort AS (
    SELECT rider_id, MIN(ride_date) AS first_date FROM valid_rides GROUP BY rider_id
),
activity AS (
    SELECT DISTINCT v.rider_id, CAST(DATE_TRUNC('month', c.first_date) AS DATE) AS cohort_start,
           (v.ride_date - c.first_date) / 30 AS month_number
    FROM valid_rides v INNER JOIN rider_cohort c ON v.rider_id = c.rider_id
),
cohort_size AS (
    SELECT CAST(DATE_TRUNC('month', first_date) AS DATE) AS cohort_start, COUNT(*) AS cohort_size
    FROM rider_cohort GROUP BY 1
)
SELECT TO_CHAR(a.cohort_start, 'YYYY-MM') AS cohort_month, a.month_number, s.cohort_size,
       COUNT(DISTINCT a.rider_id) AS active_riders,
       ROUND(COUNT(DISTINCT a.rider_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a INNER JOIN cohort_size s ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
