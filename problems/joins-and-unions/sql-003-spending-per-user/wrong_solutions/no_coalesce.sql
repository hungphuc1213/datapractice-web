-- Expected verdict: WA
-- Bug: No COALESCE -> total_spent is NULL instead of 0
SELECT u.user_id, u.full_name, u.city, SUM(t.amount) AS total_spent, COUNT(t.txn_id) AS success_txn_count
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id AND t.status = 'success'
GROUP BY u.user_id, u.full_name, u.city;
