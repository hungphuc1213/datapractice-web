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
)

SELECT
    learner_id,
    MIN(purchased_at)                     AS first_paid_date,
    TO_CHAR(MIN(purchased_at), 'YYYY-MM') AS cohort_month
FROM valid_purchases
GROUP BY learner_id;
