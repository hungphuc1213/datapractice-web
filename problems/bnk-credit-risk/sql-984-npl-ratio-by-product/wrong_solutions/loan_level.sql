-- Expected verdict: WA
-- Bug: ignores the customer rule
-- Bug (vi): bỏ qua quy tắc theo khách hàng
SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE days_past_due > 90), 0) AS npl_outstanding,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE days_past_due > 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct FROM loans GROUP BY product ORDER BY npl_ratio_pct DESC, product;
