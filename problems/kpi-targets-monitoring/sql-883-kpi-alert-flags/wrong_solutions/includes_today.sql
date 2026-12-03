-- Expected verdict: WA
-- Bug: the window includes the current day (a spike dampens its own baseline)
-- Bug (vi): cửa sổ tính cả ngày hiện tại (ngày bất thường làm loãng chính baseline của nó)
WITH w AS (SELECT metric, day, value, AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS baseline,
                  COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n FROM daily_kpi)
SELECT metric, day, value, ROUND(baseline, 2) AS baseline, ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
       CASE WHEN ABS((value - baseline) * 100 / baseline) > 20 THEN 'ALERT' ELSE 'OK' END AS status
FROM w WHERE n = 7 ORDER BY metric, day;
