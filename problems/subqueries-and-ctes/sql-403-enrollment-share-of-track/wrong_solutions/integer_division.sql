-- Expected verdict: WA
-- Bug: 100 * paid_amount / total with integers -> the percentage is truncated (33 instead of 33.33)
-- Bug (vi): 100 * paid_amount / total với số nguyên → phần trăm bị cắt (33 thay vì 33.33)
SELECT e.enrollment_id, e.track, e.paid_amount,
       (SELECT SUM(e2.paid_amount) FROM enrollments e2
        WHERE e2.track = e.track AND e2.status = 'paid') AS track_total,
       ROUND(100 * e.paid_amount / (SELECT SUM(e3.paid_amount) FROM enrollments e3
        WHERE e3.track = e.track AND e3.status = 'paid'), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid';
