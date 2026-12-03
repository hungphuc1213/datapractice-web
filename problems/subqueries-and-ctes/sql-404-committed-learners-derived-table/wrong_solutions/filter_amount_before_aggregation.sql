-- Expected verdict: WA
-- Bug: Puts paid_amount >= 200 on individual enrollments (WHERE) instead of on the aggregated total
-- Bug (vi): Đặt paid_amount >= 200 cho từng lượt ghi danh (WHERE) thay vì cho tổng đã tổng hợp
SELECT l.learner_id, l.full_name, s.paid_enrollments, s.total_paid
FROM (
    SELECT learner_id, COUNT(*) AS paid_enrollments, SUM(paid_amount) AS total_paid
    FROM enrollments
    WHERE status = 'paid' AND learner_id IS NOT NULL AND paid_amount >= 200
    GROUP BY learner_id
) AS s
INNER JOIN learners l ON l.learner_id = s.learner_id
WHERE s.paid_enrollments >= 3;
