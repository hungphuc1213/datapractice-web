-- Expected verdict: WA
-- Bug: on a tie keeps the smaller change_id
-- Bug (vi): khi đồng thời điểm lại lấy change_id nhỏ hơn
WITH r AS (SELECT customer_id, address, updated_at, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, change_id) AS rn,
                  COUNT(*) OVER (PARTITION BY customer_id) AS changes FROM address_changes)
SELECT customer_id, address, updated_at, changes FROM r WHERE rn = 1 ORDER BY customer_id;
