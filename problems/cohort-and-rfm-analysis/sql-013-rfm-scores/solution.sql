WITH valid_txn AS (
    SELECT
        txn_id,
        user_id,
        txn_date,
        amount
    FROM transactions
    WHERE status = 'success'
      AND user_id IS NOT NULL
),

snapshot AS (
    SELECT MAX(txn_date) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_txn
),

rfm_raw AS (
    SELECT
        v.user_id,
        s.snapshot_date - MAX(v.txn_date) AS recency_days,   -- DATE - DATE = INTEGER days
        COUNT(DISTINCT v.txn_id)          AS frequency,
        SUM(v.amount)                     AS monetary
    FROM valid_txn v
    CROSS JOIN snapshot s
    GROUP BY v.user_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency_days DESC, user_id ASC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, user_id ASC)     AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, user_id ASC)      AS m_score
    FROM rfm_raw
)

SELECT
    user_id,
    recency_days,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score;
