-- Expected verdict: WA
-- Bug: multiplies by the rounded share (target no longer sums to the annual figure)
-- Bug (vi): nhân với tỷ trọng đã làm tròn (tổng target không còn khớp cả năm)
SELECT (s.month + INTERVAL '1 year')::date AS month_2026, ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
       ROUND(a.target * ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 0) / 100, 0) AS target
FROM sales_2025 s CROSS JOIN annual_target a ORDER BY month_2026;
