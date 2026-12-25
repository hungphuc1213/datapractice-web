-- Expected verdict: WA
-- Bug: counts cancelled appointments as no-shows
-- Bug (vi): tính cả lịch đã hủy là vắng hẹn
SELECT department, COUNT(*) AS expected_visits, COUNT(*) FILTER (WHERE status <> 'done') AS no_shows,
       ROUND(COUNT(*) FILTER (WHERE status <> 'done') * 100.0 / COUNT(*), 1) AS no_show_pct, COALESCE(SUM(fee) FILTER (WHERE status <> 'done'), 0) AS lost_fees
FROM appointments GROUP BY department ORDER BY no_show_pct DESC, department;
