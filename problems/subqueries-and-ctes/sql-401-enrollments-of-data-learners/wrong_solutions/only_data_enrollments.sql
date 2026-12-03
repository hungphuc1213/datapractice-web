-- Expected verdict: WA
-- Bug: Filters track in the outer query -> returns only the Data enrollments, not the full history
-- Bug (vi): Lọc track ở truy vấn ngoài → chỉ trả về các lượt ghi danh Data, không phải toàn bộ lịch sử
SELECT enrollment_id, learner_id, track, paid_amount, enrolled_on
FROM enrollments
WHERE status = 'paid'
  AND track = 'Data'
  AND learner_id IS NOT NULL;
