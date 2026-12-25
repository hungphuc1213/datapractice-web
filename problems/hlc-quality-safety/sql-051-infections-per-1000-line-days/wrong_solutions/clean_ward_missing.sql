-- Expected verdict: WA
-- Bug: loses the ward without infections
-- Bug (vi): làm mất khoa không có ca nhiễm khuẩn nào
WITH d AS (SELECT ward, SUM(line_days) AS line_days FROM line_days GROUP BY ward),
i AS (SELECT ward, COUNT(*) AS n FROM infections WHERE status = 'confirmed' GROUP BY ward)
SELECT d.ward, d.line_days, COALESCE(i.n, 0) AS infections, ROUND(COALESCE(i.n, 0) * 1000.0 / d.line_days, 2) AS rate_per_1000,
       CASE WHEN d.line_days < 500 THEN 'Too few line days' WHEN COALESCE(i.n, 0) * 1000.0 / d.line_days > 2 THEN 'Above target' ELSE 'On target' END AS note
FROM d JOIN i ON i.ward = d.ward ORDER BY d.ward;
