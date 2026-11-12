-- Expected verdict: WA
-- Bug: Cohort is based on every transaction (failed included) -> users land in the wrong cohort
WITH first_any AS (
    SELECT user_id, CAST(DATE_TRUNC('month', MIN(txn_date)) AS DATE) AS cohort_start
    FROM transactions WHERE user_id IS NOT NULL GROUP BY user_id
),
valid_txn AS (
    SELECT user_id, CAST(DATE_TRUNC('month', txn_date) AS DATE) AS txn_month
    FROM transactions WHERE status = 'success' AND user_id IS NOT NULL
),
activity AS (
    SELECT DISTINCT v.user_id, f.cohort_start,
           CAST(
               (EXTRACT(YEAR FROM v.txn_month) - EXTRACT(YEAR FROM f.cohort_start)) * 12
             + (EXTRACT(MONTH FROM v.txn_month) - EXTRACT(MONTH FROM f.cohort_start))
           AS INTEGER) AS month_number
    FROM valid_txn v INNER JOIN first_any f ON v.user_id = f.user_id
),
cohort_size AS (
    SELECT cohort_start, COUNT(DISTINCT user_id) AS cohort_size FROM activity GROUP BY cohort_start
)
SELECT TO_CHAR(a.cohort_start, 'YYYY-MM') AS cohort_month, a.month_number, s.cohort_size,
       COUNT(DISTINCT a.user_id) AS active_users,
       ROUND(COUNT(DISTINCT a.user_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a INNER JOIN cohort_size s ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
