WITH valid_txn AS (
    SELECT
        user_id,
        CAST(DATE_TRUNC('month', txn_date) AS DATE) AS txn_month
    FROM transactions
    WHERE status = 'success'
      AND user_id IS NOT NULL
),

user_cohort AS (
    SELECT
        user_id,
        MIN(txn_month) AS cohort_start
    FROM valid_txn
    GROUP BY user_id
),

activity AS (
    SELECT DISTINCT
        v.user_id,
        c.cohort_start,
        CAST(
            (EXTRACT(YEAR FROM v.txn_month) - EXTRACT(YEAR FROM c.cohort_start)) * 12
          + (EXTRACT(MONTH FROM v.txn_month) - EXTRACT(MONTH FROM c.cohort_start))
        AS INTEGER) AS month_number
    FROM valid_txn v
    INNER JOIN user_cohort c
        ON v.user_id = c.user_id
),

cohort_size AS (
    SELECT
        cohort_start,
        COUNT(*) AS cohort_size
    FROM user_cohort
    GROUP BY cohort_start
)

SELECT
    TO_CHAR(a.cohort_start, 'YYYY-MM')                          AS cohort_month,
    a.month_number,
    s.cohort_size,
    COUNT(DISTINCT a.user_id)                                   AS active_users,
    ROUND(COUNT(DISTINCT a.user_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a
INNER JOIN cohort_size s
    ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
