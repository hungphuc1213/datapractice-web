-- Expected verdict: WA
-- Bug: Forgets payment_status = 'paid' -> a refunded / failed payment made earlier becomes the first purchase
-- Bug (vi): Quên payment_status = 'paid' → một thanh toán hoàn tiền / thất bại trước đó thành lần mua đầu tiên
WITH valid_purchases AS (
    SELECT
        purchase_id,
        learner_id,
        purchased_at,
        amount
    FROM purchases
    WHERE learner_id IS NOT NULL
      AND amount > 0
)

SELECT
    learner_id,
    MIN(purchased_at)                     AS first_paid_date,
    TO_CHAR(MIN(purchased_at), 'YYYY-MM') AS cohort_month
FROM valid_purchases
GROUP BY learner_id;
