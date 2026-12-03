-- Expected verdict: WA
-- Bug: snapshot_date = MAX(purchased_at) (forgets + 1 day) -> recency off by one
-- Bug (vi): Snapshot_date = MAX(purchased_at) (quên + 1 ngày) → recency lệch một ngày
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
    SELECT MAX(purchased_at) AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_purchases
)

SELECT
    v.learner_id,
    s.snapshot_date - MAX(v.purchased_at) AS recency_days,   -- DATE - DATE = INTEGER days
    COUNT(DISTINCT v.purchase_id)         AS frequency,
    SUM(v.amount)                         AS monetary
FROM valid_purchases v
CROSS JOIN snapshot s
GROUP BY v.learner_id, s.snapshot_date;
