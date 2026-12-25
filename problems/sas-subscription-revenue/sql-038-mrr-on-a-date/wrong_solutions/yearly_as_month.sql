-- Expected verdict: WA
-- Bug: adds a whole year of payment to one month
-- Bug (vi): cộng tiền của cả năm vào một tháng
SELECT plan, COUNT(*) AS accounts,
       ROUND(SUM(seats * price_per_seat * 1.0 / 1), 0) AS mrr,
       ROUND(SUM(seats * price_per_seat * 1.0 / 1) / COUNT(*), 0) AS arpa
FROM subscriptions
WHERE start_date <= DATE '2026-06-30' AND (end_date IS NULL OR end_date > DATE '2026-06-30')
GROUP BY plan ORDER BY plan;
