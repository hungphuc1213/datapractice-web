-- Expected verdict: WA
-- Bug: NOT IN with a subquery that returns NULL (gift-code seats) -> 0 rows
-- Bug (vi): NOT IN với subquery trả về NULL (chỗ học bằng mã quà tặng) → 0 dòng
SELECT learner_id, full_name
FROM learners
WHERE learner_id NOT IN (
    SELECT learner_id FROM enrollments WHERE track = 'Design' AND status = 'paid'
);
