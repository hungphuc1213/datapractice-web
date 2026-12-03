-- Expected verdict: WA
-- Bug: f_score ties broken by learner_id only (skips monetary ASC) -> different scores for equal frequency
-- Bug (vi): F_score phân định chỉ bằng learner_id (bỏ qua monetary ASC) → điểm khác nhau dù cùng frequency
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

snapshot AS (
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- day after the latest valid purchase
    FROM valid_purchases
),

rfm_raw AS (
    SELECT
        v.learner_id,
        s.snapshot_date - MAX(v.purchased_at) AS recency_days,
        COUNT(DISTINCT v.purchase_id)         AS frequency,
        SUM(v.amount)                         AS monetary
    FROM valid_purchases v
    CROSS JOIN snapshot s
    GROUP BY v.learner_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        learner_id,
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC, learner_id ASC)           AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, learner_id ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, learner_id ASC)                AS m_score
    FROM rfm_raw
)

SELECT
    learner_id,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score
ORDER BY rfm_code DESC, learner_id ASC;
