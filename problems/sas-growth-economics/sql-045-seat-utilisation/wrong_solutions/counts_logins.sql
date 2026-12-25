-- Expected verdict: WA
-- Bug: counts logins, so ten visits of one user fill ten seats
-- Bug (vi): đếm lượt đăng nhập nên mười lần vào của một người lấp đầy mười seat
WITH u AS (SELECT account, COUNT(user_id) AS used FROM logins WHERE login_date > DATE '2026-06-30' - 30 GROUP BY account)
SELECT a.account, a.seats, COALESCE(u.used, 0) AS seats_used, ROUND(COALESCE(u.used, 0) * 100.0 / a.seats, 1) AS utilisation_pct,
       CASE WHEN COALESCE(u.used, 0) >= 0.9 * a.seats THEN 'Offer more seats' WHEN COALESCE(u.used, 0) < 0.5 * a.seats THEN 'Downgrade risk' ELSE 'Healthy' END AS action,
       (a.seats - COALESCE(u.used, 0)) * a.price_per_seat AS unused_mrr
FROM accounts a LEFT JOIN u ON u.account = a.account ORDER BY unused_mrr DESC, a.account;
