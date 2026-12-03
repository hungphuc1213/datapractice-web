-- Expected verdict: WA
-- Bug: The subquery does not filter status -> refunded enrollments inflate track_total
-- Bug (vi): Subquery không lọc status → lượt ghi danh bị hoàn tiền làm phình track_total
SELECT e.enrollment_id, e.track, e.paid_amount,
       (SELECT SUM(e2.paid_amount) FROM enrollments e2 WHERE e2.track = e.track) AS track_total,
       ROUND(100.0 * e.paid_amount / (SELECT SUM(e3.paid_amount) FROM enrollments e3
        WHERE e3.track = e.track), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid';
