-- Expected verdict: WA
-- Bug: treats exactly 90 days as non-performing
-- Bug (vi): coi đúng 90 ngày đã là nợ xấu
WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst >= 90), 0) AS npl_outstanding,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE worst >= 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
