-- Expected verdict: WA
-- Bug: Forgets status = 'paid' -> refunded enrollments are counted and summed
-- Bug (vi): Quên status = 'paid' → lượt ghi danh bị hoàn tiền vẫn được đếm và cộng
SELECT l.learner_id, l.full_name, s.paid_enrollments, s.total_paid
FROM (
    SELECT learner_id, COUNT(*) AS paid_enrollments, SUM(paid_amount) AS total_paid
    FROM enrollments
    WHERE learner_id IS NOT NULL
    GROUP BY learner_id
) AS s
INNER JOIN learners l ON l.learner_id = s.learner_id
WHERE s.paid_enrollments >= 3 AND s.total_paid >= 200;
