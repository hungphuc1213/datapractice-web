-- Expected verdict: WA
-- Bug: joins on MAX(updated_at): a tie returns two rows for one customer
-- Bug (vi): JOIN theo MAX(updated_at): đồng thời điểm trả hai dòng cho một khách
WITH m AS (SELECT customer_id, MAX(updated_at) AS last_at, COUNT(*) AS changes FROM address_changes GROUP BY customer_id)
SELECT a.customer_id, a.address, a.updated_at, m.changes FROM address_changes a
JOIN m ON m.customer_id = a.customer_id AND m.last_at = a.updated_at ORDER BY a.customer_id;
