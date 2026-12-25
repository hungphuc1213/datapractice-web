-- Expected verdict: WA
-- Bug: computes the ratio on the number of loans
-- Bug (vi): tính tỷ lệ theo số khoản vay
WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) AS npl_outstanding,
       ROUND(COUNT(*) FILTER (WHERE worst > 90) * 100.0 / COUNT(*), 2) AS npl_ratio_pct FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
