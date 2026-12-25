-- Expected verdict: WA
-- Bug: counts every loan that is still late, even if its bucket did not change
-- Bug (vi): tính mọi khoản còn trễ, kể cả khi nhóm nợ không đổi
WITH b AS (SELECT *, CASE WHEN dpd = 0 THEN '0 current' WHEN dpd <= 30 THEN '1 1-30' WHEN dpd <= 60 THEN '2 31-60' WHEN dpd <= 90 THEN '3 61-90' ELSE '4 90+' END AS bucket,
                  LEAD(dpd) OVER (PARTITION BY loan_id ORDER BY month_end) AS next_dpd FROM loan_status)
SELECT bucket, SUM(outstanding) AS balance, COALESCE(SUM(outstanding) FILTER (WHERE next_dpd > 0), 0) AS rolled_balance,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE next_dpd > 0), 0) * 100.0 / SUM(outstanding), 2) AS roll_rate_pct
FROM b WHERE bucket <> '4 90+' AND next_dpd IS NOT NULL GROUP BY bucket ORDER BY bucket;
