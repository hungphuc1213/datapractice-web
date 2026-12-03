-- Expected verdict: WA
-- Bug: only flags drops (deviation < -20)
-- Bug (vi): chỉ gắn cờ khi giảm (deviation < -20)
WITH w AS (SELECT metric, day, value, AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline,
                  COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n FROM daily_kpi)
SELECT metric, day, value, ROUND(baseline, 2) AS baseline, ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
       CASE WHEN (value - baseline) * 100 / baseline < -20 THEN 'ALERT' ELSE 'OK' END AS status
FROM w WHERE n = 7 ORDER BY metric, day;
