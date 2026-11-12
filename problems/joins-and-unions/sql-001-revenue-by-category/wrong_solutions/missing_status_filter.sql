-- Expected verdict: WA
-- Bug: Forgets to filter status = 'success'
SELECT m.category, SUM(t.amount) AS total_revenue, COUNT(t.txn_id) AS txn_count
FROM transactions t
INNER JOIN merchants m ON t.merchant_id = m.merchant_id
GROUP BY m.category;
