-- Expected verdict: WA
-- Bug: Compares with the overall average instead of the user's own average
SELECT t.txn_id, t.user_id, t.amount,
    ROUND((SELECT AVG(amount) FROM transactions WHERE status = 'success'), 2) AS user_avg_amount
FROM transactions t
WHERE t.status = 'success' AND t.user_id IS NOT NULL
  AND t.amount > (SELECT AVG(amount) FROM transactions WHERE status = 'success');
