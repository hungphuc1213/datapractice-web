-- Expected verdict: WA
-- Bug: Uses >= -> users with a single transaction (amount = average) slip in
SELECT t.txn_id, t.user_id, t.amount,
    ROUND((SELECT AVG(t2.amount) FROM transactions t2 WHERE t2.user_id = t.user_id AND t2.status = 'success'), 2) AS user_avg_amount
FROM transactions t
WHERE t.status = 'success' AND t.user_id IS NOT NULL
  AND t.amount >= (SELECT AVG(t3.amount) FROM transactions t3 WHERE t3.user_id = t.user_id AND t3.status = 'success');
