SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
       ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p
CROSS JOIN report_period r
WHERE p.paid_at >= r.start_date
  AND p.paid_at < r.end_date + 1
GROUP BY p.method
ORDER BY amount DESC, p.method;
