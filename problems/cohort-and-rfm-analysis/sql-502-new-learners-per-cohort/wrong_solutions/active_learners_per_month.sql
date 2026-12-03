-- Expected verdict: WA
-- Bug: Counts distinct learners who paid in each month (active, not new learners)
-- Bug (vi): Đếm số học viên khác nhau có trả tiền trong mỗi tháng (học viên hoạt động, không phải học viên mới)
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
SELECT TO_CHAR(purchased_at, 'YYYY-MM') AS cohort_month, COUNT(DISTINCT learner_id) AS new_learners
FROM valid_purchases
GROUP BY TO_CHAR(purchased_at, 'YYYY-MM')
ORDER BY cohort_month;
