-- Expected verdict: WA
-- Bug: LEFT JOIN + WHERE track <> 'Design' -> Design buyers who also bought other tracks slip in
-- Bug (vi): LEFT JOIN + WHERE track <> 'Design' → người đã mua Design và cả mảng khác vẫn lọt vào
SELECT DISTINCT l.learner_id, l.full_name
FROM learners l
LEFT JOIN enrollments e
    ON e.learner_id = l.learner_id
   AND e.status = 'paid'
WHERE e.enrollment_id IS NULL
   OR e.track <> 'Design';
