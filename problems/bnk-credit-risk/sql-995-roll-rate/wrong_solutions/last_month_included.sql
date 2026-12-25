-- Expected verdict: WA
-- Bug: keeps the last month, whose future is unknown
-- Bug (vi): giữ cả tháng cuối, khi tương lai chưa biết
WITH b AS (SELECT *, CASE WHEN dpd = 0 THEN '0 current' WHEN dpd <= 30 THEN '1 1-30' WHEN dpd <= 60 THEN '2 31-60' WHEN dpd <= 90 THEN '3 61-90' ELSE '4 90+' END AS bucket,
                  LEAD(dpd) OVER (PARTITION BY loan_id ORDER BY month_end) AS next_dpd FROM loan_status)
SELECT bucket, SUM(outstanding) AS balance, COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) AS rolled_balance,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) * 100.0 / SUM(outstanding), 2) AS roll_rate_pct
FROM b WHERE bucket <> '4 90+'  GROUP BY bucket ORDER BY bucket;
