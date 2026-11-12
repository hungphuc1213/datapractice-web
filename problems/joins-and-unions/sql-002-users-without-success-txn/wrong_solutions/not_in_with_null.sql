-- Expected verdict: WA
-- Bug: NOT IN with a subquery that returns NULL -> 0 rows as soon as one user_id is NULL
SELECT user_id, full_name
FROM users
WHERE user_id NOT IN (SELECT user_id FROM transactions WHERE status = 'success');
