-- Expected verdict: WA
-- Bug: divides disbursed loans by all applications
-- Bug (vi): chia số giải ngân cho mọi hồ sơ
SELECT channel, COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE decision = 'approved') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE decision <> 'pending'), 0), 2) AS approval_rate_pct,
       ROUND(COUNT(disbursed_date) * 100.0 / COUNT(*), 2) AS take_up_rate_pct,
       ROUND(AVG(disbursed_date - applied_date), 1) AS avg_days_to_cash
FROM applications GROUP BY channel ORDER BY channel;
