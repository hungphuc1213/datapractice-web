-- Expected verdict: WA
-- Bug: BETWEEN stops at 00:00:00 of the last day
-- Bug (vi): BETWEEN dừng ở 00:00:00 của ngày cuối kỳ
SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
       ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p
CROSS JOIN report_period r
WHERE p.paid_at BETWEEN r.start_date AND r.end_date
GROUP BY p.method
ORDER BY amount DESC, p.method;
