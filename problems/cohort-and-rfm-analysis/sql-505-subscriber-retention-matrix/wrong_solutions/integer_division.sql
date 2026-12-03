-- Expected verdict: WA
-- Bug: active * 100 / cohort_size with integers -> percentages are truncated (33 instead of 33.33)
-- Bug (vi): Active * 100 / cohort_size với số nguyên → phần trăm bị cắt (33 thay vì 33.33)
WITH valid_purchases AS (
    SELECT
        purchase_id,
        learner_id,
        purchased_at,
        amount
    FROM purchases
    WHERE payment_status = 'paid'
      AND learner_id IS NOT NULL
      AND amount > 0
),

monthly_activity AS (
    SELECT DISTINCT
        learner_id,
        CAST(DATE_TRUNC('month', purchased_at) AS DATE) AS activity_start
    FROM valid_purchases
),

cohort AS (
    SELECT
        learner_id,
        MIN(activity_start) AS cohort_start
    FROM monthly_activity
    GROUP BY learner_id
),

activity AS (
    SELECT
        a.learner_id,
        c.cohort_start,
        CAST(
            (EXTRACT(YEAR FROM a.activity_start) - EXTRACT(YEAR FROM c.cohort_start)) * 12
          + (EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start))
        AS INTEGER) AS month_number
    FROM monthly_activity a
    INNER JOIN cohort c
        ON a.learner_id = c.learner_id
),

cohort_counts AS (
    SELECT
        cohort_start,
        COUNT(*) FILTER (WHERE month_number = 0) AS cohort_size,
        COUNT(*) FILTER (WHERE month_number = 1) AS active_m1,
        COUNT(*) FILTER (WHERE month_number = 2) AS active_m2,
        COUNT(*) FILTER (WHERE month_number = 3) AS active_m3
    FROM activity
    GROUP BY cohort_start
)

SELECT
    TO_CHAR(cohort_start, 'YYYY-MM')            AS cohort_month,
    cohort_size,
    ROUND(cohort_size * 100.0 / cohort_size, 2) AS m0_pct,
    ROUND(active_m1 * 100 / cohort_size, 2)   AS m1_pct,
    ROUND(active_m2 * 100 / cohort_size, 2)   AS m2_pct,
    ROUND(active_m3 * 100 / cohort_size, 2)   AS m3_pct
FROM cohort_counts
ORDER BY cohort_month;
