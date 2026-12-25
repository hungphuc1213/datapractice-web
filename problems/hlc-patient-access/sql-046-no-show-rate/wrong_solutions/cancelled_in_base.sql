-- Expected verdict: WA
-- Bug: keeps cancelled appointments in the denominator: the rate looks lower
-- Bug (vi): giữ lịch đã hủy trong mẫu số nên tỷ lệ trông thấp hơn
SELECT department, COUNT(*) AS expected_visits, COUNT(*) FILTER (WHERE status = 'no_show') AS no_shows,
       ROUND(COUNT(*) FILTER (WHERE status = 'no_show') * 100.0 / COUNT(*), 1) AS no_show_pct, COALESCE(SUM(fee) FILTER (WHERE status = 'no_show'), 0) AS lost_fees
FROM appointments GROUP BY department ORDER BY no_show_pct DESC, department;
