-- Expected verdict: WA
-- Bug: BETWEEN start AND end + 1 also takes midnight of the next day
-- Bug (vi): BETWEEN start AND end + 1 lấy luôn 00:00 của ngày hôm sau
SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount, ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p CROSS JOIN report_period r WHERE p.paid_at BETWEEN r.start_date AND r.end_date + 1
GROUP BY p.method ORDER BY amount DESC, p.method;
