-- Expected verdict: WA
-- Bug: Ignores status -> learners whose Design enrollments were all refunded are wrongly excluded
-- Bug (vi): Bỏ qua status → học viên có mọi lượt Design bị hoàn tiền bị loại sai
SELECT l.learner_id, l.full_name
FROM learners l
WHERE NOT EXISTS (
    SELECT 1 FROM enrollments e WHERE e.learner_id = l.learner_id AND e.track = 'Design'
);
