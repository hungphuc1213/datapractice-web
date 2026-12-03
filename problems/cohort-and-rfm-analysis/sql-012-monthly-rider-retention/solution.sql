WITH valid_rides AS (
    SELECT
        rider_id,
        CAST(DATE_TRUNC('month', ride_date) AS DATE) AS ride_month
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
),

rider_cohort AS (
    SELECT
        rider_id,
        MIN(ride_month) AS cohort_start
    FROM valid_rides
    GROUP BY rider_id
),

activity AS (
    SELECT DISTINCT
        v.rider_id,
        c.cohort_start,
        CAST(
            (EXTRACT(YEAR FROM v.ride_month) - EXTRACT(YEAR FROM c.cohort_start)) * 12
          + (EXTRACT(MONTH FROM v.ride_month) - EXTRACT(MONTH FROM c.cohort_start))
        AS INTEGER) AS month_number
    FROM valid_rides v
    INNER JOIN rider_cohort c
        ON v.rider_id = c.rider_id
),

cohort_size AS (
    SELECT
        cohort_start,
        COUNT(*) AS cohort_size
    FROM rider_cohort
    GROUP BY cohort_start
)

SELECT
    TO_CHAR(a.cohort_start, 'YYYY-MM')                          AS cohort_month,
    a.month_number,
    s.cohort_size,
    COUNT(DISTINCT a.rider_id)                                   AS active_riders,
    ROUND(COUNT(DISTINCT a.rider_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a
INNER JOIN cohort_size s
    ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
