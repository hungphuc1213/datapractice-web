SELECT
    u.user_id,
    u.full_name
FROM users u
LEFT JOIN transactions t
    ON u.user_id = t.user_id
   AND t.status = 'success'   -- filter in ON, not WHERE, to keep users without success txn
WHERE t.txn_id IS NULL;
