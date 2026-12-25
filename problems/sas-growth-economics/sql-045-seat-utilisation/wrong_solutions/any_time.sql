-- Expected verdict: WA
-- Bug: counts people who left the team months ago
-- Bug (vi): tính cả người đã rời team từ mấy tháng trước
WITH u AS (SELECT account, COUNT(DISTINCT user_id) AS used FROM logins GROUP BY account)
SELECT a.account, a.seats, COALESCE(u.used, 0) AS seats_used, ROUND(COALESCE(u.used, 0) * 100.0 / a.seats, 1) AS utilisation_pct,
       CASE WHEN COALESCE(u.used, 0) >= 0.9 * a.seats THEN 'Offer more seats' WHEN COALESCE(u.used, 0) < 0.5 * a.seats THEN 'Downgrade risk' ELSE 'Healthy' END AS action,
       (a.seats - COALESCE(u.used, 0)) * a.price_per_seat AS unused_mrr
FROM accounts a LEFT JOIN u ON u.account = a.account ORDER BY unused_mrr DESC, a.account;
