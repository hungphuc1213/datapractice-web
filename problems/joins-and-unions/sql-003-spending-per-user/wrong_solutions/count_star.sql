-- Expected verdict: WA
-- Bug: COUNT(*) instead of COUNT(t.txn_id) -> users without transactions are counted as 1
SELECT u.user_id, u.full_name, u.city, COALESCE(SUM(t.amount), 0) AS total_spent, COUNT(*) AS success_txn_count
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id AND t.status = 'success'
GROUP BY u.user_id, u.full_name, u.city;
