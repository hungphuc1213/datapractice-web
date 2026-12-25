-- Expected verdict: WA
-- Bug: joins before adding up, so every infection is counted three times
-- Bug (vi): nối bảng trước khi cộng nên mỗi ca bị đếm ba lần
SELECT d.ward, SUM(d.line_days) AS line_days, COUNT(i.case_id) AS infections, ROUND(COUNT(i.case_id) * 1000.0 / SUM(d.line_days), 2) AS rate_per_1000,
       CASE WHEN SUM(d.line_days) < 500 THEN 'Too few line days' WHEN COUNT(i.case_id) * 1000.0 / SUM(d.line_days) > 2 THEN 'Above target' ELSE 'On target' END AS note
FROM line_days d LEFT JOIN infections i ON i.ward = d.ward AND i.status = 'confirmed' GROUP BY d.ward ORDER BY d.ward;
