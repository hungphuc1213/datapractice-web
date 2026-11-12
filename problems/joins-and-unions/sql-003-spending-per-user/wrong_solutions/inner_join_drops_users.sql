-- Expected verdict: WA
-- Bug: INNER JOIN -> users without transactions disappear
SELECT u.user_id, u.full_name, u.city, SUM(t.amount) AS total_spent, COUNT(t.txn_id) AS success_txn_count
FROM users u
INNER JOIN transactions t ON u.user_id = t.user_id
WHERE t.status = 'success'
GROUP BY u.user_id, u.full_name, u.city;
