SELECT
    e.enrollment_id,
    e.track,
    e.paid_amount,
    (
        SELECT SUM(e2.paid_amount)
        FROM enrollments e2
        WHERE e2.track = e.track
          AND e2.status = 'paid'
    ) AS track_total,
    ROUND(100.0 * e.paid_amount / (
        SELECT SUM(e3.paid_amount)
        FROM enrollments e3
        WHERE e3.track = e.track
          AND e3.status = 'paid'
    ), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid'
ORDER BY e.track, e.enrollment_id;
