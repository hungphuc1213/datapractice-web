SELECT
    l.learner_id,
    l.full_name
FROM learners l
WHERE NOT EXISTS (
    SELECT 1
    FROM enrollments e
    WHERE e.learner_id = l.learner_id
      AND e.track = 'Design'
      AND e.status = 'paid'
)
ORDER BY l.learner_id;
