-- Expected verdict: WA
-- Bug: Non-correlated subquery -> divides by the revenue of the whole marketplace, not of the track
-- Bug (vi): Subquery không tương quan → chia cho doanh thu của toàn sàn, không phải của mảng
SELECT e.enrollment_id, e.track, e.paid_amount,
       (SELECT SUM(paid_amount) FROM enrollments WHERE status = 'paid') AS track_total,
       ROUND(100.0 * e.paid_amount / (SELECT SUM(paid_amount) FROM enrollments WHERE status = 'paid'), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid';
