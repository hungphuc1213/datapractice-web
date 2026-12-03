-- Expected verdict: WA
-- Bug: Pivots a long retention table with MAX(CASE ...) -> NULL instead of 0.00 when nobody was active
-- Bug (vi): Xoay một bảng giữ chân dạng dài bằng MAX(CASE ...) → NULL thay vì 0.00 khi không ai hoạt động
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
    SELECT a.learner_id, c.cohort_start,
           CAST(
                   (EXTRACT(YEAR FROM a.activity_start) - EXTRACT(YEAR FROM c.cohort_start)) * 12
                 + (EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start))
               AS INTEGER) AS month_number
    FROM monthly_activity a JOIN cohort c ON a.learner_id = c.learner_id
),
sizes AS (SELECT cohort_start, COUNT(*) AS cohort_size FROM cohort GROUP BY cohort_start),
long_table AS (
    SELECT a.cohort_start, a.month_number, s.cohort_size,
           ROUND(COUNT(*) * 100.0 / s.cohort_size, 2) AS pct
    FROM activity a JOIN sizes s ON a.cohort_start = s.cohort_start
    GROUP BY a.cohort_start, a.month_number, s.cohort_size
)
SELECT TO_CHAR(cohort_start, 'YYYY-MM') AS cohort_month, cohort_size,
       MAX(CASE WHEN month_number = 0 THEN pct END) AS m0_pct,
       MAX(CASE WHEN month_number = 1 THEN pct END) AS m1_pct,
       MAX(CASE WHEN month_number = 2 THEN pct END) AS m2_pct,
       MAX(CASE WHEN month_number = 3 THEN pct END) AS m3_pct
FROM long_table
GROUP BY cohort_start, cohort_size
ORDER BY cohort_month;
