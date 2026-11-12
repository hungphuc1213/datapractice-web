-- Expected verdict: WA
-- Bug: Ignores status -> misses users who only have failed/refunded transactions
SELECT u.user_id, u.full_name
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id
WHERE t.txn_id IS NULL;
