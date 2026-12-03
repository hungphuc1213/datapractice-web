-- Expected verdict: WA
-- Bug: The subquery does not filter status -> learners whose Data enrollments were all refunded slip in
-- Bug (vi): Subquery không lọc status → học viên có mọi lượt Data bị hoàn tiền vẫn lọt vào
SELECT enrollment_id, learner_id, track, paid_amount, enrolled_on
FROM enrollments
WHERE status = 'paid'
  AND learner_id IN (SELECT learner_id FROM enrollments WHERE track = 'Data');
