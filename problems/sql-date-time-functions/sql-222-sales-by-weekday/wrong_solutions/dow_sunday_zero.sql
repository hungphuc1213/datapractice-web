-- Expected verdict: WA
-- Bug: EXTRACT(DOW) numbers Sunday 0 instead of 7
-- Bug (vi): EXTRACT(DOW) đánh số Chủ Nhật là 0 thay vì 7
SELECT EXTRACT(DOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
       COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 1;
