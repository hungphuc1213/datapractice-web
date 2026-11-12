-- Expected verdict: WA
-- Bug: LEFT JOIN from transactions -> an extra row with category = NULL for merchants that do not exist
SELECT m.category, SUM(t.amount) AS total_revenue, COUNT(t.txn_id) AS txn_count
FROM transactions t
LEFT JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.status = 'success'
GROUP BY m.category;
