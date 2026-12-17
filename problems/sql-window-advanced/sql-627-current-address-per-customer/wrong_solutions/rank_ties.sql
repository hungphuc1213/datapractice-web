-- Expected verdict: WA
-- Bug: RANK keeps every row tied at rank 1
-- Bug (vi): RANK giữ mọi dòng đồng hạng 1
WITH r AS (SELECT customer_id, address, updated_at, RANK() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn,
                  COUNT(*) OVER (PARTITION BY customer_id) AS changes FROM address_changes)
SELECT customer_id, address, updated_at, changes FROM r WHERE rn = 1 ORDER BY customer_id;
