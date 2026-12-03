-- Expected verdict: WA
-- Bug: splits the target equally (÷ 12)
-- Bug (vi): chia đều target (÷ 12)
SELECT (s.month + INTERVAL '1 year')::date AS month_2026, ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
       ROUND(a.target / 12.0, 0) AS target
FROM sales_2025 s CROSS JOIN annual_target a ORDER BY month_2026;
