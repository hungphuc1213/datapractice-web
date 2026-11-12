-- Expected verdict: WA
-- Bug: Puts status = 'success' in WHERE after the LEFT JOIN -> always 0 rows
SELECT u.user_id, u.full_name
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id
WHERE t.status = 'success' AND t.txn_id IS NULL;
