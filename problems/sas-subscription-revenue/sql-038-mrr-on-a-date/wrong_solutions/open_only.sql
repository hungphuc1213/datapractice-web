-- Expected verdict: WA
-- Bug: drops customers who gave notice but still pay on 30 June
-- Bug (vi): bỏ mất khách đã báo ngừng nhưng vẫn còn trả tiền vào 30/6
SELECT plan, COUNT(*) AS accounts,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END), 0) AS mrr,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) / COUNT(*), 0) AS arpa
FROM subscriptions
WHERE start_date <= DATE '2026-06-30' AND end_date IS NULL
GROUP BY plan ORDER BY plan;
