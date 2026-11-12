-- Expected verdict: WA
-- Bug: Average over every transaction (failed/refunded included)
SELECT txn_id, user_id, amount
FROM transactions
WHERE status = 'success'
  AND amount > (SELECT AVG(amount) FROM transactions);
