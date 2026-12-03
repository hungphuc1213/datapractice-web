-- Expected verdict: WA
-- Bug: snapshot_date = MAX(purchased_at) of the raw table + 1 -> a later failed / gift row shifts recency
-- Bug (vi): Snapshot_date = MAX(purchased_at) của bảng gốc + 1 → một dòng thất bại / quà tặng xảy ra sau làm lệch recency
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
    SELECT MAX(purchased_at) + 1 AS snapshot_date
    FROM purchases
)

SELECT
    v.learner_id,
    s.snapshot_date - MAX(v.purchased_at) AS recency_days,   -- DATE - DATE = INTEGER days
    COUNT(DISTINCT v.purchase_id)         AS frequency,
    SUM(v.amount)                         AS monetary
FROM valid_purchases v
CROSS JOIN snapshot s
GROUP BY v.learner_id, s.snapshot_date;
