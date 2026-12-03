-- Expected verdict: WA
-- Bug: month_number = days since the first purchase / 30 -> wrong at month boundaries
-- Bug (vi): Month_number = số ngày từ lần mua đầu / 30 → sai ở ranh giới tháng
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
firsts AS (
    SELECT learner_id, MIN(purchased_at) AS first_paid_date FROM valid_purchases GROUP BY learner_id
)
SELECT DISTINCT
    v.learner_id,
    TO_CHAR(f.first_paid_date, 'YYYY-MM') AS cohort_month,
    TO_CHAR(v.purchased_at, 'YYYY-MM')    AS activity_month,
    (v.purchased_at - f.first_paid_date) / 30 AS month_number
FROM valid_purchases v
JOIN firsts f ON f.learner_id = v.learner_id;
