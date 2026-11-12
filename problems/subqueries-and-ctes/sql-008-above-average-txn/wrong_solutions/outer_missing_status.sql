-- Expected verdict: WA
-- Bug: Forgets the status filter in the outer query -> failed transactions leak in
SELECT txn_id, user_id, amount
FROM transactions
WHERE amount > (SELECT AVG(amount) FROM transactions WHERE status = 'success');
