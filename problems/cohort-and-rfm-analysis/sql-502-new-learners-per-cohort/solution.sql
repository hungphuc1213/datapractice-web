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

first_purchase AS (
    SELECT
        learner_id,
        MIN(purchased_at) AS first_paid_date
    FROM valid_purchases
    GROUP BY learner_id
)

SELECT
    TO_CHAR(first_paid_date, 'YYYY-MM') AS cohort_month,
    COUNT(*)                            AS new_learners
FROM first_purchase
GROUP BY TO_CHAR(first_paid_date, 'YYYY-MM')
ORDER BY cohort_month;
