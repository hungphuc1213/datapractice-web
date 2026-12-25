-- Expected verdict: WA
-- Bug: counts cancelled orders: a lost customer looks active
-- Bug (vi): tính cả đơn hủy: khách đã mất trông như còn hoạt động
WITH r AS (
    SELECT customer_id, DATE '2026-06-30' - MAX(order_date) AS recency_days, COUNT(*) AS frequency, SUM(amount) AS monetary
    FROM orders WHERE order_date <= DATE '2026-06-30' GROUP BY customer_id
)
SELECT customer_id, recency_days, frequency, monetary,
       CASE WHEN recency_days <= 90 AND frequency >= 5 THEN 'Champion' WHEN recency_days <= 90 THEN 'Active' WHEN frequency >= 5 THEN 'At risk' ELSE 'Lost' END AS segment
FROM r ORDER BY customer_id;
