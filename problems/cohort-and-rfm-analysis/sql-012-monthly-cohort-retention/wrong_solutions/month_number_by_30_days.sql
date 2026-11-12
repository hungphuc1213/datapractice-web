-- Expected verdict: WA
-- Bug: month_number = days / 30 -> wrong at month boundaries (Jan 31 -> Feb 1 gives 0)
WITH valid_txn AS (
    SELECT user_id, txn_date FROM transactions WHERE status = 'success' AND user_id IS NOT NULL
),
user_cohort AS (
    SELECT user_id, MIN(txn_date) AS first_date FROM valid_txn GROUP BY user_id
),
activity AS (
    SELECT DISTINCT v.user_id, CAST(DATE_TRUNC('month', c.first_date) AS DATE) AS cohort_start,
           (v.txn_date - c.first_date) / 30 AS month_number
    FROM valid_txn v INNER JOIN user_cohort c ON v.user_id = c.user_id
),
cohort_size AS (
    SELECT CAST(DATE_TRUNC('month', first_date) AS DATE) AS cohort_start, COUNT(*) AS cohort_size
    FROM user_cohort GROUP BY 1
)
SELECT TO_CHAR(a.cohort_start, 'YYYY-MM') AS cohort_month, a.month_number, s.cohort_size,
       COUNT(DISTINCT a.user_id) AS active_users,
       ROUND(COUNT(DISTINCT a.user_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a INNER JOIN cohort_size s ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
