-- Expected verdict: WA
-- Bug: frequency = COUNT(DISTINCT purchased_at) -> two purchases on the same day count once
-- Bug (vi): Frequency = COUNT(DISTINCT purchased_at) → hai giao dịch cùng ngày chỉ tính một lần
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
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_purchases
)

SELECT
    v.learner_id,
    s.snapshot_date - MAX(v.purchased_at) AS recency_days,   -- DATE - DATE = INTEGER days
    COUNT(DISTINCT v.purchased_at)        AS frequency,
    SUM(v.amount)                         AS monetary
FROM valid_purchases v
CROSS JOIN snapshot s
GROUP BY v.learner_id, s.snapshot_date;
