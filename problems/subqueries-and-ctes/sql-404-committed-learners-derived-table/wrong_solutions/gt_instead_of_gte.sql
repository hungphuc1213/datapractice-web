-- Expected verdict: WA
-- Bug: total_paid > 200 -> learners who paid exactly 200 USD are lost
-- Bug (vi): Total_paid > 200 → mất học viên trả đúng 200 USD
SELECT l.learner_id, l.full_name, s.paid_enrollments, s.total_paid
FROM (
    SELECT learner_id, COUNT(*) AS paid_enrollments, SUM(paid_amount) AS total_paid
    FROM enrollments
    WHERE status = 'paid' AND learner_id IS NOT NULL
    GROUP BY learner_id
) AS s
INNER JOIN learners l ON l.learner_id = s.learner_id
WHERE s.paid_enrollments >= 3 AND s.total_paid > 200;
