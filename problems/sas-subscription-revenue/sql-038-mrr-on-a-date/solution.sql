SELECT plan, COUNT(*) AS accounts,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END), 0) AS mrr,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) / COUNT(*), 0) AS arpa
FROM subscriptions
WHERE start_date <= DATE '2026-06-30' AND (end_date IS NULL OR end_date > DATE '2026-06-30')
GROUP BY plan ORDER BY plan;
