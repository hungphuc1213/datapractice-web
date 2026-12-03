-- Expected verdict: WA
-- Bug: Counts the purchases made in the first month instead of learners
-- Bug (vi): Đếm số giao dịch trong tháng đầu thay vì số học viên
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
    SELECT learner_id, MIN(purchased_at) AS first_paid_date FROM valid_purchases GROUP BY learner_id
)
SELECT TO_CHAR(f.first_paid_date, 'YYYY-MM') AS cohort_month, COUNT(*) AS new_learners
FROM first_purchase f
JOIN valid_purchases v
  ON v.learner_id = f.learner_id
 AND DATE_TRUNC('month', v.purchased_at) = DATE_TRUNC('month', f.first_paid_date)
GROUP BY TO_CHAR(f.first_paid_date, 'YYYY-MM')
ORDER BY cohort_month;
