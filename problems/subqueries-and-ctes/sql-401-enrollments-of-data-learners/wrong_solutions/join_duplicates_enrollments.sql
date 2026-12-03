-- Expected verdict: WA
-- Bug: INNER JOIN to the Data enrollments instead of IN -> enrollments are repeated for learners with several Data enrollments
-- Bug (vi): INNER JOIN với các lượt ghi danh Data thay vì IN → lượt ghi danh bị lặp với học viên có nhiều lượt Data
SELECT e.enrollment_id, e.learner_id, e.track, e.paid_amount, e.enrolled_on
FROM enrollments e
INNER JOIN enrollments d
    ON d.learner_id = e.learner_id
   AND d.track = 'Data'
   AND d.status = 'paid'
WHERE e.status = 'paid';
