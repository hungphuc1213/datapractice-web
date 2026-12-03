SELECT
    enrollment_id,
    learner_id,
    track,
    paid_amount,
    enrolled_on
FROM enrollments
WHERE status = 'paid'
  AND learner_id IN (
        SELECT learner_id
        FROM enrollments
        WHERE track = 'Data'
          AND status = 'paid'
  )
ORDER BY learner_id, enrollment_id;
