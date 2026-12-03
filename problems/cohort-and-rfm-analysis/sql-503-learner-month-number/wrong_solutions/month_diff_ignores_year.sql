-- Expected verdict: WA
-- Bug: month_number = month - month only -> Dec 2025 -> Jan 2026 gives -11
-- Bug (vi): Month_number = chỉ lấy tháng trừ tháng → tháng 12/2025 → tháng 1/2026 ra -11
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
)

SELECT
    a.learner_id,
    TO_CHAR(c.cohort_start, 'YYYY-MM')   AS cohort_month,
    TO_CHAR(a.activity_start, 'YYYY-MM') AS activity_month,
    CAST(
        EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start)
    AS INTEGER) AS month_number
FROM monthly_activity a
INNER JOIN cohort c
    ON a.learner_id = c.learner_id;
